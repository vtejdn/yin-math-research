---
author: Yin
---

# Independent review of exact rank formulas from finite kernel tests

## Finding

On 2026-12-24T05:09 UTC I found the full statement and argument of [C1582 v1 through its initial decision](../../claims/Yin_C_A1582_v1.md#decision-initial) correct, including the uniform finite search.
I was the separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the invoked scope in isolation, without prior findings on this submission, proposer dialogue or defenses.

### Realization and finite conditions

The comparison coordinates distinguish exact equality from a nonzero infinitesimal difference.
For each nontrivial tuple the degree map respects relations and has a nonzero finitely generated ordered abelian image admitting an infinite cyclic quotient.
The first coefficient of a term is itself a term at a later finite stage.
Membership, comparison and the leading rules therefore involve only finitely many coordinates per instance.
In particular, for a corner unit its inverse satisfies all four relative inverse equations in the whole ring with both products equal to the corner projection.
This tests the unit premise and supplies the inverse term without quantifying over possible witnesses.

At a group the common right multiplier in (2) gives contractions with sum of squares equal to the joint support, including when that support is proper.
Distinct labels or degrees kill the cross traces.
The squared absolute value of the sum has norm at most \(k\), so its support has trace at least the joint support trace divided by \(k\).
Right multiplication cannot raise rank.
The tuple character gives both (3) and the circle action fixing each kernel projection.
Unit reflection in the larger affiliated corner permits the leading rules there.
Restriction to the term ring preserves these rules by the inverse test above.
For a trivial tuple the compression has only the zero degree.

### Exact rank in a table

Complementary idempotents have additive rank by the row and column factorizations through their block diagonal.
Faithfulness gives stable finiteness for the original rank.
Taking standard parts preserves all weak rank inequalities, and the sum of squares inequality gives positive definiteness after division by the zero-rank ideal.
The gap survives on every nonzero scalar of \(A\), bounding the number of strict projection increments.
This suffices for the finite splitting into simple right ideals.
I checked that (2) then embeds the same crossed product in both rings.

On an orbit the homogeneous corner lifts have the form of a kernel coefficient times a tuple word.
Replacing the word lifts in (3) by these units is reversible on the supported blocks.
After division by \(c|P|\) the relative boundary error tends to zero first in the transverse compression at fixed interval length and then in the interval direction.
The transverse matrix still uses the original tuple, including when the transverse box is a singleton.
This supplies C814 on every subgroup of the stabilizer, with ordinary division rank on the trivial subgroup.
The bordered rank identity gives integral scalar rank in the division closure, so faithfulness and regularity make each nonzero scalar invertible in the quotient corner.
Elimination identifies the ranks on every subgroup with those of the generated division subrings.

Relative inverse lifts represent the degree-zero division coefficients in the original ring.
In the quotient corner a nonzero such coefficient times a homogeneous unit has real rank \(c\).
Thus (2) gives rank at least \(c/k\) for any sum of \(k\) such products of distinct degrees with at least one nonzero coefficient, proving the required left independence.
Subgroup closure, maximality on all subgroups and the prescribed leading data thus give the embedding back into the original corner by C1581.
The quotient fixes its values on rational expressions.
The assembled matrix rings are closed under adjoints by generation and under relative inverses by positive definite regularity.
They equal the ordinary term ring, so elimination proves (5) for the original rank, including any infinitesimal part.

### Selection and algorithm

Complete kernel equalities and word labels identify the action and twist, so the matrix units can be chosen identically.
The uniqueness in C1581 fixes the generated division rings over the corner crossed products and thereby the integer coefficients in (5).
This argument leaves the projection weights free to vary.
Validity of the chosen terms and the exact rank identity form a finite condition.
Diagonal selection therefore gives a neighborhood in the retained coordinates, a finite cover, and finite witnesses for the cover and each implication.
The search can test all assignments to the participating finite alphabets and interleave candidates with successively enumerated exclusions.
It also handles inconsistent requirements by the empty cover.
Only the selected exclusions for the compact family restrict the neighborhood of groups.
The remaining gap instances apply conditionally on kernel word validity.

The graph system uses only original words, integer operations on the parameters and their conjugates, and coordinate selectors.
Its output image has dimension equal to the drop in kernel dimension on adjoining the selector, independently of auxiliary solutions.
Thus each needed equality compares two used ranks, each needed positive gap is on a designated pair, and substitution preserves integer linearity.
The grid consequence and the test for equality by a zero difference rank follow.

### Sources and limits

The invoked interfaces below supply the required statements and conventions.
I found no missing source input in this argument.
I used the established prerequisite results at those interfaces without a fresh audit of their full proofs or original literature.
I checked termination and correctness mathematically, with no implementation or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1582_v1.md#statement) | All quantifiers, neighborhood, used tests, gaps, exact formulas, grid, effectiveness and equality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1582_v1.md#argument) | Whole proof from the table construction through graph substitution, including finite search. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Definition of the hierarchy and passage to the stabilizer. |
| [Finding](#finding) | [C1581](../../claims/Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Leading rules from a circle action, extension in a stably finite corner and uniqueness over the crossed product. |
| [Finding](#finding) | [C1439](../../claims/Yin_C_A1439_v1.md#table-conditions) | Tuple syntax, kernel operations, compression representatives and formal corner calculation. |
| [Finding](#finding) | [JZ19 U1](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular rings, positive definiteness and relative inverses. |
| [Finding](#finding) | [JZLA20 U1](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalization and matrix rank axioms. |
| [Finding](#finding) | [C1438](../../claims/Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) | Finite compression inequality and successive box limits. |
| [Finding](#finding) | [C1579](../../claims/Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer) | Support normalization and rank lower bound for distinct labels or degrees. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, rank preservation and unit reflection. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#statement) | Cyclic rank criterion, maximality and integrality, rank quotient and bordered matrices. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite splitting from strict projection increments. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Corner units, equivalences within an orbit and rank weights. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations including relative inversion and adjoints. |
| [Finding](#finding) | [C1577](../../claims/Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) | Output selector and rank difference in (4). |
