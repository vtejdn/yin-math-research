---
author: Yin
---

# Independent review of the injective lift at bounded scalar Mahler measure

## Finding

At 2026-12-31T01:42 UTC an isolated agent for Yin, outside proof development, checked the entire statement and argument of C2648 v1, including both directions of the tests.
The initial inputs were the fixed mathematics, the direct inputs identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules.
The reviewer saw no earlier findings, development discussion or author defense and relied on no earlier review verdict.
The argument establishes the stated reduction, including the exact corrections at finite order.
The reduction alone gives neither a lower bound for the surviving tests nor individual finiteness on them.

### Normalization and factors

By the [rank assertion of C2646](../../claims/Yin_C_A2646_v1.md#scalar-variables-and-group-labels), injectivity excludes an identically zero determinant.
At zero character every supported exponent is eligible in its [linearization](../../claims/Yin_C_A2646_v1.md#linearization-at-a-chosen-coefficient).
Changing a chosen row toggles its scalar exponent by \(1-2a_i\), even when several labels coincide in the group.
The static determinant is \(c\), and replacing arbitrary equally many rows by alternatives gives \(c\) times the corresponding mixed minor, as in the [denominator calculation](../../claims/Yin_C_A2646_v1.md#why-the-size-and-denominators-depend-only-on-the-chosen-coefficients).
Deleting the blocks above the diagonal preserves each balanced minor and zeros the others.
The triangular factorization and prefix rank estimate of [C2645](../../claims/Yin_C_A2645_v1.md#the-graph-for-the-change-of-basis) preserve both the full logarithm and injectivity in this step.

In a nonsingleton component the coefficient from a shortest path in the expansion of \(U_{ij}\) cannot cancel.
A walk with the same interior monomial has the same length, and its first different successor would be a shortcut.
Both directions therefore give nonzero rational functions, so the mixed derivative in (4) excludes separate factors and inactive variables.
Multiaffinity forces disjoint variable sets in a polynomial factorization, and the constant term excludes variable factors upon localization.
The loop and loopless singleton cases give a linear factor and a unit respectively.
The [width calculation of C2647](../../claims/Yin_C_A2647_v1.md#splitting-a-variable) makes every dividing unit binomial primitive and irreducible.
After the change in (3) its associated block must have constant term one and one other term involving every active variable.
The shortest directed cycle has no extra internal arrow, so its vertex set contributes a nonzero principal determinant.
The binomial forces this set to be the entire component and the edge product to have modulus one.

Back substitution around a cycle gives the ordered product of the labels with \(r-1\) minus signs.
The [full determinant rule of C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies to these bounded matrices with summed trace, including elementary shears and their unit triangular products.
The infinite cyclic law gives zero logarithm by the circle mean.
At finite order the minus sign always gives a kernel, and the plus sign gives a kernel exactly for even order.
For odd \(h\) the product for the plus sign has modulus two, hence the correction is \((\log 2)/h\), including \(h=1\).
Adding finitely many such terms also preserves a value of negative infinity.

### Compression and integrality

The residual polynomial is \(D p'\) up to sign, monomial and coordinate inversions.
Its constant coefficient before these changes has modulus \(D\).
By [C2647](../../claims/Yin_C_A2647_v1.md#statement) and its [zero-budget induction](../../claims/Yin_C_A2647_v1.md#induction-on-the-measure-budget), \(d\le N(B)-1\), every coefficient is bounded by \(e^{m(f)}\le 3^B\), and zero measure leaves one term.
Dimension zero forces \(p'=1\), including an empty residual block, so the remaining full logarithm is zero by [C2645](../../claims/Yin_C_A2645_v1.md#removing-labelled-rows).
For positive dimension its [effective bound](../../claims/Yin_C_A2645_v1.md#effective-coefficient-bound) applies with principal bound \(3^B\) and mixed denominator \(D\).
The coordinate projection preserves every equality between sums of supported exponents, hence all moments of the squared modulus.
Compact support determines the law, so the logarithmic integrals agree even at the singular endpoint.
A binomial factor after projection pairs all terms because widths add and the other factor uses disjoint active variables.
Every pair lifts with unchanged coefficient ratio and the same difference by injectivity on the exponent span.
This would factor \(p'\) by a discarded binomial.

For the row basis \(L\), the integrality of \(L^{-1}\) and \(SL^{-1}\) follows by expressing the generators in that basis.
Every maximal minor of the stacked generators is zero or a signed minor of \(S\), allowing the empty minor.
Consequently \(D\det L\) is integral by multilinearity, so \(h=\det L^{-1}\) divides \(D\).
The column scaling and subsequent triangular basis reduction give positive determinant \(D\) and entries bounded by \(D\) while preserving integrality after multiplication by \(S\).
Thus \(F=SE\) has entries bounded by \(dK_dD^d\), giving the claimed coefficient sum even before collection.
Right multiplication adds exactly \(\log D\) in the summed trace and multiplies the scalar determinant by \(D\).
All choices of matrices and formal words precede evaluation in the group.

### Quantifiers and sources

The forward bound uses a finite minimum over the indicated integer ranges and zero.
Conversely the independent rank-one presentation has torus norm at most the collected coefficient sum \(L_1\), so \(1+nL_1\) is a valid integer budget.
These conversions preserve the group or class, and an individual input needs only its own budget.
Only the [last implication of C2541](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) uses all torsion-free groups together.
Finiteness on that entire injective class supplies integer ranks there.
Successive rank increases of one select a square injective submatrix of equal rank, so comparison of upper singular counts compares the omitted logarithms in the required direction.
Rank zero contributes zero.
This reasoning gives no such integrality implication from finiteness on a single group.

For source completeness the reviewer verified [Al Ahmadieh, arXiv:2309.00806v2, pp. 10–11](../../literature/pdf/AlA26--arxiv-v2.pdf#page=10), Lemma 5.1 and Theorem 5.2, for the factorization of the generic diagonal determinant over a field.
Inverting the variables and multiplying by their product yields the determinant used here, with a loopless singleton becoming constant.
The citation gives attribution and the local proof supplies the factorization step.
No missing direct source was identified.
The review checked the specified project inputs at their actual uses and did not re-audit their upstream dependencies or the external paper as a whole.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2648 v1 statement](../../claims/Yin_C_A2648_v1.md#statement) | Entire statement, arbitrary coefficient and group substitutions, cycle corrections, effective bounds and all equivalences. |
| [Finding](#finding) | [C2648 v1 argument](../../claims/Yin_C_A2648_v1.md#argument) | Whole proof, direct mathematical inputs, source attribution and the scope of the applications to A0006 v2. |
