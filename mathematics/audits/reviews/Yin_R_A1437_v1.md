---
author: Yin
---
# Uncut logarithms on intervals and arbitrary Følner sets in a cyclic quotient

## Finding

At 2026-12-23T21:08 UTC I independently checked the full statement and argument of [C1480 v1 as submitted](../../claims/Yin_C_A1480_v1.md#decision-initial) for Yin.
I had no role in the development of the proof.
I inspected the proposal and its mathematical inputs in isolation, without prior findings on the submission, proposer discussion or defenses.
I found the proof valid for both equivalences, their stated variants and the torsion-free implications.
I checked the accepted inputs at the uses below and the two Task statements for scope.
This finding covers neither a fresh proof of all the inputs nor completion of either Task.

### The interval test

In the [site coordinates](../../claims/Yin_C_A1474_v1.md#a-whole-row-section), \(a_s z^s\) contributes \(z^i a_s z^{-i}\) at \(j=i+s\).
A translation applies a common trace-preserving automorphism.
In \([I_m,A z]\) the first site's second input goes only to the preceding row, which receives no other input.
That summand retains any infinite negative logarithm of \(A\), even though the full group row Gram matrix is \(I_m+AA^*\).
The singleton test in (2) also gives determinant class on \(K\).

The cyclic quotient is locally indicable, so the common denominator permits C1436 and the determinant class transfer of C1437.
Each orbit stabilizer is infinite cyclic, and the powers of its homogeneous generator give a skew Laurent ring with an automorphism of the corner division ring.
In either division algorithm the multiple canceling the top term has lowest exponent at least that of the dividend.
Thus each subtraction leaves zero or a polynomial of strictly smaller span, and each pivot restart strictly decreases the pivot span.
Clearing the row after the column preserves the cleared column.
If \(ATC=D\) in the expanded matrix coordinates and \(H\) inverts just the nonzero diagonal entries of \(D\) in the larger division ring, then \(HD\) is a diagonal zero-one projection.
Hence \(Q=C(HD)C^{-1}\) belongs to the smaller matrix ring, \(TQ=T\), and \(Q=(C H A)T\).
These identities survive reassembly and passage to affiliated columns, including a zero summand.

C516 supplies the logarithms required in C1479 for \(T\), the coefficients of \(Q\) and every fixed end block.
For lengths at least \(2w\) the two strips of \(w\) columns in a component are disjoint, including at equality.
Each gap uses only its two facing strips, with finitely many relative configurations for short gaps and separated blocks for long gaps.
The exterior half-lines each use one strip.
Thus for \(m\) components the cost is \(O(m+1)\), and a shift by \(h\) loses at most \(m|h|\) sites.
Both are negligible relative to the total length as the minimum length increases.

### The arbitrary-set test

For the right coefficient \(b_s\) the block of \(z^s b_s\) on input \(j\) is \(\alpha^j(b_s)\) in row \(j-s\).
This matches the translated graph imposed by \(D\) before the shift.
The free \(u\) cancels the entire interior output and has no exterior effect.
Write \(B=B_P\), let \(J\) insert the exterior output into the last block of \(W_P\) with zeros elsewhere, and let \(X\) select the input \(x\).
On affiliated columns the graph gives \(J\operatorname{im}B\subseteq\operatorname{im}W_P\), and all preimages have \(x\) fixed modulo \(\ker B\).
Consequently
\[
        B^\dagger=(B^\dagger B)X W_P^\dagger J(BB^\dagger).
\]
The two support projections and both coordinate maps are contractions.
Using threshold one for these factors in the [product tail bound](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) gives \(L_-(B)\le L_-(W_P)\) with no dimension factor.
The fixed \(W\) has bounded norm and a fixed number of input types, so (2) gives (3) uniformly.

Depth is 1-Lipschitz.
The old exterior receives only columns of depth at most \(w\), and these cannot reach a deleted site of depth greater than \(2w\).
This yields the asserted direct summand after removing zero columns.
Every retained site exits \(P\) under one of the finitely many shifts of size at most \(2w\).
Applying (3) to that strip therefore gives the vanishing normalized boundary cost required by C1479.

Conversely the interval can absorb the entire preceding selection before the new copies are placed beyond the propagation range of one another and of the interval.
The copies take fraction \(1/(j+1)\), so the sets are Følner, while the normalized integral is at most \((-j^3+Cj)/(j+1)\), including the possibility of negative infinity.
For the direct product the two inputs of \([T(z^2),zI]\) on doubled sites reach opposite parities.
The first block preserves the old singular law off zero and the second has zero logarithmic cost, so the same contradiction applies under the row Gram restriction.

### Coefficients and group classes

Scaling by an integer \(d\ge1\) preserves the lower Gram bound and adds rank times \(\log d\) to the integral.
The column count controls this correction on all sets and C1477 on the adjoint gives the normalized rank limit on Følner sets.
Zero padding preserves the positive singular law when passing between square and rectangular determinant class tests.
The identity coset gives the same trace law on the finitely generated support subgroup.
In the full torsion-free class C1108 turns failure of complex rank integrality into an individual divergence in the same class.
For finite presentations C1396 with central subgroup of order one keeps the output finitely presented and torsion-free.
Thus the respective individual hypotheses supply denominator one, and subtracting rank from the column number gives the nullity in A0004.
No uniform complexity bound follows from this argument.

### Source scope

The cited project results supply the required interfaces.
The submission proves the elementary diagonal reduction locally but omits attribution for this classical result.
I checked the statement of [Levandovskyy and Schindelar, arXiv:1003.3785v1, §4.1, Theorem 4.1, pp. 18–19](https://arxiv.org/pdf/1003.3785v1#page=18).
It gives diagonal equivalence for rectangular matrices over a left and right Euclidean domain, which applies by the two divisions above.
The additional divisibility conditions are unused.
This reference supplies attribution only and should accompany the local reduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1480_v1.md#statement) | Both equivalences, unions of long intervals, restricted tests, integral coefficients and both torsion-free scopes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1480_v1.md#argument) | Entire proof including the test matrices, kernel idempotent, gap estimates, graph and strip reduction, dilution and conditional rank implications. |
| [Finding](#finding) | [C1479](../../claims/Yin_C_A1479_v1.md#decision-reviewed-boundary-test) | Whole column sections, relative inverses and sufficiency of the boundary test. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Common matrix coordinates and division rings on the finite central orbits. |
| [Finding](#finding) | [C1437](../../claims/Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) | Determinant class for the infinite cyclic extension. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails and exact graph equations for the stacked coefficients. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Rank bounds on the adjoint sections used for scaling. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Conditional torsion-free divergence from complex rank failure. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial central subgroup case with finite presentation preserved. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and normalization of the torsion-free individual assertion only. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Scope of the conditional implication for finitely presented groups only. |
