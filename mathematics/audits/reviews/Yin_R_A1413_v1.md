---
author: Yin
---
# Logarithmic bounds for mixed scalar sums and bordered matrices

## Finding

At 2026-12-23T18:16 UTC I independently checked the full statement, argument and examples of [C1457 v1 through its initial decision](../../claims/Yin_C_A1457_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in developing the proof and received the proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on this submission.
The proof passes at the stated scope, including the computability assertions under the promises.

### Scalar recovery

For \(u\in\operatorname{supp}B_i\) and \(s,t,t'\in\operatorname{supp}p_i\), starting at \(u t^{-1}\) and moving by right factors \(s t'^{-1}\) keeps every reachable label in \(u s_i^{-1}L(p_i)\).
Above the cut each surviving position of an individual fraction must therefore lie in a pairwise overlap, a supplied rational coset or the leading singleton.
The same covering works for complete cancellation with the empty cut.
Conjugating an overlap witness by a point of the intersection gives the required right coset.
The normal and malnormal examples obey the intersection condition, with the stipulated restrictions on the orders.

If \(y,z\) lie in two right cosets then \(y z^{-1}\) belongs to both subgroups, and the same implication holds after translating the cosets independently on the right.
Thus, once equal subgroups are combined, only finitely many monomials can change families and only finitely many output positions can receive contributions from different families for a fixed \(i\).
The part below \(x\) maps strictly below \(F_i(x)\), so each separate upper product is polynomial.
This is exactly the hypothesis for recovery in C1452.
Right translation pulls every cut back to an interval on the subgroup, and evaluation at \(1\) is injective there because every nonzero division ring element acts invertibly.
These facts justify (7) and the assigned sums within each family, even when a denominator subgroup meets a coefficient subgroup in an arbitrary subgroup.

Substitution leaves the discarded rational terms and the numerators \(b_i^- -\sum_\lambda q_{i\lambda}\).
They vanish in the zero case.
Otherwise the strict output inequalities give coefficient zero after widening, and inversion at the unique maximizing term of \(p_i\) brings the output back to \(x\).
The remaining coefficient \(a\ne0\) gives the nonsingular scalar Schur complement and (9) by C1452.
Only the arithmetic and series recovery use the smaller field \(E\), which need not be closed under complex conjugation.
The determinant comparison and adjoints use the complex algebras.

### Matrices and estimates

Elimination over each subgroup division ring annihilates the remaining rectangle in that block by maximality.
Its pivots have logarithmic inverses by the individual leading expressions.
For a scalar block the identity \(p_i^{-1}g=g(g^{-1}p_i g)^{-1}\) gives precisely (4), including distinct indices from a single block.
The residual rank is at most two and is attained by the triangular minor when both off-corner parts are nonzero.
With at most one such part the residual has just one possible nonzero row or column, so the scalar test gives its full minor, possibly empty.
Adjoining eliminated rows and columns preserves the inverse formula and gives equal rank for the deletion comparison.
The inner inverse construction of C1420 applies in the complex adjoint-closed ring, including rank zero and padding.
The logarithms add over the individual pivots by shear factorization with summed trace.
For two rows the complement is \(c_2-c_1p_1^{-1}p_2=-S p_2\), giving exactly the two asserted choices of minor without conditions on the second row.

### Finite tests

Restriction to the marked group preserves the actual inverses and trace, and intersecting the family with it preserves the promises.
Any failure of overlap containment is witnessed by two finite words in support differences.
Failure of equality of two conjugates meeting nontrivially has a common nonidentity witness and a word distinguishing membership.
Together with C1451's uniform order criterion these give the needed enumerable exclusions.
For the finite identities one can check membership of all coefficient letters in a chosen representative subgroup and regroup by coset using word differences.
This suffices even for coincident subgroup names.
C1456 verifies the resulting identities on finite tuples.
The checked equations and arrows imply the conclusion without certifying an infinite support cut.

Compactness gives finite witnesses both for coverage and for excluding conflicting answers on two copies with common base data.
The latter works because both copies admit the same complex realization and every specified inversion has the same affiliated value, including the zero convention.
Finite word tests then give local constancy at fixed coefficients.
For size \(h\), \(\ell_G(P)=\ell_G(bP)-h\log|b|\), confirming the factor \(b^h\) in the numerator.
The computable degree and coefficient bounds absorb all extra nonvanishing factors on a row.
The empty product is one, and after collecting integral coefficients their maximum absolute value is bounded by the total absolute sum, giving (6).

### Sources and limits

The cited interfaces suffice.
I checked the order and action conventions against [Gra20](../literature/Gra20/Yin_U001.md#identification-over-the-group-algebra), the subfield scope against [JZLA20, Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof) and the logarithmic unit and trace conventions against [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I found no missing source input at this scope.
I used the recorded source inspections and the cited project results at their invoked scopes without reauditing the original external proofs.
This finding covers the proof of termination and the stated bounds, with no implementation, practical size estimate or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1457_v1.md#statement) | All scalar and matrix hypotheses and conclusions, examples, finite tests and estimates (3), (5) and (6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1457_v1.md#argument) | Complete proof from the mixed series through coset recovery, elimination, certificates and removal of auxiliary data. |
| [Finding](#finding) | [C1452](../../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Recovery on finitely many right cosets and the labeled Schur realization giving (9). |
| [Finding](#finding) | [C1450](../../claims/Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Reachable supports, subdivision above the cut and separation of translated cosets. |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Restricted order criterion, interval cuts and leading expressions in subgroup rings. |
| [Finding](#finding) | [C1456](../../claims/Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Subfield and subgroup restriction, finite tests for expression values and effective compact searches. |
| [Finding](#finding) | [C1420](../../claims/Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Border shape, full minor, inverse and projection formulas, trace comparisons, coefficient realization and two-copy search. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion for affiliated values, inverses and the trace. |
