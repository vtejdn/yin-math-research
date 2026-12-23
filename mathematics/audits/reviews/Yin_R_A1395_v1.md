---
author: Yin
---
# Finite rank tables and leading terms in affiliated corners

## Finding

At 2026-12-23T16:15 UTC I independently reviewed the full statement and argument of [C1439 v1 through its initial decision](../../claims/Yin_C_A1439_v1.md#decision-initial) dated 2026-12-23T16:12 UTC.
I worked for Yin in an isolated agent context and took no part in developing the proof.
I received the fixed proposal, access to its mathematical prerequisites and applicable rules, with no development discussion, author defense or prior verdict on this submission.
I checked the proposal against the cited mathematics and consulted the findings on those prerequisites at the invoked interfaces.

**The claim passes at its stated scope.**
The rank conditions suffice even on a table with no given operator realization.
The tests for the leading terms give formal inversions in the indicated affiliated corners without an integrability premise.

### Tables and corners

For each finite tuple the relation tests make the quotient of its exponent lattice by the zero signs an image of the tuple subgroup.
The order forces torsion freeness, and a nontrivial tuple has a nonzero image by the letter test.
This gives a free abelian image of positive finite rank, hence a cyclic quotient.
For a trivial tuple, including the empty tuple, the signs are forced to be zero.
Kernel membership for a given presentation, distinctness of degrees and coincidences in \(P+S\) all use finite lists of word or sign tests.
Thus each conditional failure, including a failure of a compression bound, is enumerable using finite alphabets and rational ranks.

On actual inputs C1436 and C399 v4 (8) give the prescribed rank grid over the regular closure for the stated unital coefficient subring.
The common left multiplier in C1436 reduces the first independence condition to disjoint Fourier supports.
For the second, the coefficient operations stay in the algebra over the kernel of the chosen character on the preimage group.
Fourier separation then isolates each term.
These same subgroup inclusions preserve ranks, so C1438 (2) applies with the given column count.

In the abstract rings the range projection generates the principal right ideal.
For orthogonal projections \(e,f\), the row \((e,f)\) and its adjoint have products \(e+f\) and \(\operatorname{diag}(e,f)\), each factoring through the other.
Consequently strict descent of generating projections costs at least \(1/d\) per step and splitting into minimal right ideals terminates.
Conjugation preserves \(A\), the twisting factors are kernel words, and condition 3 makes the sum by \(Q\)-labels direct.
For a central idempotent of \(A\), commuting with its range projection identifies the two.
Each orbit sum commutes with the word lifts, and splitting along this projection preserves commutation through all matrix relative inverses.
Thus the equivalences of minimal projections in C1436 give the full matrix coordinates in \(B,W\) and homogeneous units exactly at the stabilizer labels in \(pBp\).

### Rank comparison and division

Put \(c=r(p)>0\).
In changing the compression lifts and changing back, the factors beside each \(X_{b-a}\) reduce to \(p\) on both sides.
Each block is supported there since it is a sum of homogeneous corner terms.
The two factorizations give equality of ranks, so condition 4 gives C1438 (3) after division by \(c|P|\).
The inner matrix \(Y_{m'}\) still has a presentation using the same tuple, with degrees in \(\ker\eta\).
At fixed \(m'\) its transverse boundary tends to zero relative to the box, also for the singleton box in rank zero.
For \(X\) the remaining normalized error is at most \(2n\max_{\sigma\in S}|\eta(\sigma)|/(cm')\).
The second limit therefore gives C814 (3) with the prescribed right multiplication convention.

The rank divided by \(c\) is normalized at \(p\).
Every nontrivial finitely generated subgroup of \(L\) has the cyclic step just checked, and elimination over \(F\) handles the trivial subgroup.
C814 with equal ranks gives integrality.
The [Schur identities (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) used by C1436 require only actual unit pivots here.
Subtracting the pivot size gives integral normalized rank for each scalar in the division closure.
For a nonzero scalar the complements in \(p\) of both support projections then have rank zero, so its relative inverse is a corner inverse.
The assembled matrix rings are regular and closed under adjoints by their generators.
Positive definiteness and uniqueness give the ambient matrix relative inverses, forcing equality with \(W\).
For \(D_J\), every inversion can now be written with the table operations.
Absorbing the \(A\)-factor of a homogeneous unit into a nonzero left coefficient cannot give zero, since right multiplication by that unit is injective in the corner.
Condition 3 therefore gives the required independence.

### Finite identities and specialization

Fix two nonzero polynomials over any subgroup of \(\Gamma\).
Right multiplication by either embeds the left coefficient space of a box into that of a box enlarged by fixed width.
The enlarged dimension is eventually less than twice the original, giving common left multiples even in rank zero.
For \(\ker\eta\) the fractions generate exactly the division ring for \(\ker(\eta\pi)\), since the smaller crossed product contains \(F*\ker(\eta\pi)\) and lies in that division ring.
Clearing a relation on distinct powers of a lift on the left gives disjoint degree fibers.
This verifies the independence required in C1431 (1).
The separation in C514 applies simultaneously to all strict comparisons, with any primitive coordinate sufficient for an empty list.

For a sum, equalizing the left denominators gives the displayed numerator in the indicated order.
For a product, \(M_1P_1=M_2Q_2\) gives \(P_1Q_2^{-1}=M_1^{-1}M_2\).
The empty numerator case needs no such equation, and every inversion swaps two nonempty lists.
All the additional multipliers are subject to the same term and order tests.
The finite certificates can thus be enumerated without deciding which tables are realizable.

On a passing actual input the projection is fixed by the circle, and [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) reflects the tested inverses after adjoining \(1-p\).
The tuple lifts generate a unit of degree one by surjectivity.
Conjugation by any homogeneous corner unit \(t\) of degree one preserves the fixed affiliated ring.
Fourier separation of the tested finite identities makes them identities of skew Laurent polynomials there.
Each nonempty list has a unique least term with unit coefficient, so factoring it out permits geometric inversion of the remaining series with constant one.
The fraction recursion therefore holds formally, and restoring powers of \(t\) gives precisely the inverse of the first denominator term times the first numerator term.
This works even if the actual projection splits further.

### Sources and limits

I found no missing source input at the checked scope.
For the free abelian conclusion I used the [structure theorem checked for C514](Yin_R_A0457_v1.md#ordered-images-and-strict-descent) with the same finite generation and torsion freeness.
I accepted the cited project and source results at the interfaces below without reauditing their original proofs.
There are no separate worked examples in the proposal.
This review covers formal leading terms only at the C1437 interface and makes no assertion about logarithmic integrability, evaluation of an infinite series, or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1439_v1.md#statement) | All table, actual instance, orbit, division, independence and finite leading term assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1439_v1.md#argument) | Whole proof including both compressions, the algebraic corner argument, polynomial identities, enumeration and formal specialization. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Actual ranks, subgroup operations, coset independence, orbit coordinates, Schur realization and matrix assembly. |
| [Finding](#finding) | [C1438 v1](../../claims/Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite compression inequality (2), corner lift comparison and both limits from (3). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups in (8) for unital involutive subrings and finite length. |
| [Finding](#finding) | [C814 v1](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Cyclic formula (3) and integrality with equal normalized ranks. |
| [Finding](#finding) | [C1271 v1](../../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Ordered quotient, box count, fractions and independence after cyclic refinement. |
| [Finding](#finding) | [C514 v1](../../claims/Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Finite comparisons and choice of a primitive integer functional. |
| [Finding](#finding) | [JZ19 U001](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, regularity and uniqueness of matrix relative inverses. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalized Sylvester rank axioms and division closure. |
| [Finding](#finding) | [C1437 v1](../../claims/Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Formal series convention and whole lowest terms for inverse inputs and output. |
| [Finding](#finding) | [C1431 v1](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Embedded skew Laurent ring and fraction condition (1) on the chosen subgroup. |
