---
author: Yin
---
# Detecting rare character values with a fixed rational expression

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Seek an individual divergent matrix and unbounded losses at fixed complexity in the case allowing torsion. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether a fixed expression can detect an interval of character ratios, allowing a bounded factor loss in mass. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S25](Yin_S_A0025.md#one-target-at-all-powers-of-a-prime) | The cost of evaluating the large integral residual prompted a change to measuring a projection without putting the entire list of lamps in its formula. |

## Current question

For \(A=(C_p)^n\) and \(u=n/p\to0\) with \(u\log p\to\infty\), can one fixed rational regular expression on a varying discrete overgroup of \(A\) produce projections \(F\) satisfying
\[
             \theta=\tau(F\wedge Q_1)\ge c u,\qquad
             \tau(F)-\theta=o(u),
\]
where \(Q_1\) detects exactly one zero coordinate on the character group?
The expression must use only the permitted operations and a bounded list of group labels, as in [C649](../claims/Yin_C_A0649_v1.md#statement).
Even a meet of positive relative size need not suffice without the bound on the remainder.

## Inputs and obstruction

On 15 December 2026 the [two copies of the projection](../claims/Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) gave a mechanism for obtaining both negative answers in the unrestricted case.
The fixed input size is retained while singular values of order \(p^{-1/2}\) contribute on trace of order \(u\).
The relevant loss is \(u\log p\).
The [independent review](../audits/reviews/Yin_R_A0600_v1.md#finding) includes the passage from this fixed template to an individual injective Gram matrix.
The construction uses finite subgroups of increasing order.
It would leave the torsion-free questions open.

The [distance estimate](../claims/Yin_C_A0649_v1.md#distance-from-differences-of-vertex-values) rules out a short list of monomial translations which becomes sparse after changing the representatives at the vertices.
Even dense translations must pass a [local expansion test](../claims/Yin_C_A0649_v1.md#a-local-expansion-requirement-even-for-dense-labels).
The [finite calibration](../claims/Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question) shows why the two tests do not produce the projection.
There is no established case satisfying the asymptotic hypotheses.

## Next step and decision conditions

Try a marked quotient acting on the characters with a fixed nonsofic kernel.
In a given extension, compare the kernel equations at labels differing in precisely one character coordinate.
A construction must give the lower estimate on the meet and the upper estimate off it on the same sequence.
A negative test should bound the meet for dense data even when the marked limit is nonamenable, or show that the extra kernel can be removed from both estimates.
Changing the number of terms in the expression with \(p\) would lose the conclusion.

## Short intervals of character ratios

A second version works with \(A=C_p^2=\langle x,z\rangle\) and the event \(Q\) that \(z\ne1\) and \(x=z^i\) for \(0\le i<k\) on the character space.
Set \(u=k/p\to0\) with \(u\log p\to\infty\).
By [C672](../claims/Yin_C_A0672_v1.md#decision-reviewed-character-intervals) it suffices to have
\[
           \tau(F\wedge Q)\ge c u,\qquad \tau F\le C u
\]
for fixed \(c>0\) and \(C<\infty\), with no smallness requirement on their ratio.
The [frequency estimate](../claims/Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) finds many small singular values for each of many slopes.
The full minors of the prime Fourier matrix prevent the counted directions from being lost to the exact kernel.
The [review](../audits/reviews/Yin_R_A0623_v1.md#finding) covers the conversion to one injective matrix conditional on this hypothesis.

The [tests of C674](../claims/Yin_C_A0674_v1.md#decision-reviewed-detection-tests) require \(A\) to lie in the commutator subgroup and the labels to expand all small sets in every quotient retaining any part of \(A\).
Their [proof on actions](../claims/Yin_C_A0674_v1.md#actions-on-sets) permits an arbitrary kernel, with a second moment of the compressed character projection controlling the intersection.
These tests apply to arbitrary subsets of \(k\) slopes.
The [independent review](../audits/reviews/Yin_R_A0625_v1.md#finding) includes the version with independent character coordinates.

Try a presentation with \(A\) already in the commutator subgroup and with no small orbits detected by the quotient tests.
Check whether the same labels yield a sharp change of dimension when the relation \(x=z^i\) crosses an endpoint.
A family allowing a bounded number of extra intervals would still have to give the meet on the specified interval.
No detector satisfying the two estimates has been obtained.
A separate test for computing many character values is to bound the trace cost of implementing a diagonal projection on a binary character space, using the determinant of its compression against a second basis.

## Binary coordinates and arbitrary abelian groups of prime power order

On 15 December 2026 [C682](../claims/Yin_C_A0682_v1.md#decision-reviewed-character-loss) and its [review](../audits/reviews/Yin_R_A0633_v1.md#finding) gave an optimal loss for one comparison between coordinate subspaces in a finite Fourier matrix.
For a product of cyclic groups of orders \(p^{m_i}\) it is comparable, after division by the group order and averaging over the primitive central characters, to
\(\sqrt{\sum_i m_i^2}\log p\).
The ordering of the rows and columns uses the [cyclic elementary divisors](../literature/pdf/KW01--author.pdf#page=21).
The calculation at a prescribed rank allows rectangular submatrices with nontrivial kernel.

For \(d\) bits the useful projection on the negative central summand selects strings with strictly fewer than half their bits set.
An approximation in rank within \(1/65536\) of the auxiliary trace \(\delta\) is enough.
The [exterior power estimate](../claims/Yin_C_A0682_v1.md#a-positive-fraction-of-small-singular-values) prevents a small number of singular values from accounting for the whole loss.
Either such an approximation or an exact list of free labels as in (5) there would suffice if \(\delta\sqrt d\) were unbounded.
A single cyclic coordinate of order \(2^d\) instead needs \(\delta d\) unbounded in the exact version.
These conditions are necessary limits on any attempt to implement the [lists in S25](Yin_S_A0025.md#trace-loss-for-layered-matrices) under universal determinant class.

Test whether the binary weight comparison can be evaluated more cheaply than a list of independent output labels.
In using an auxiliary group, check both the error in rank and the trace of the auxiliary projection before taking the product.
The cost of realizing such a projection in a rational expression is unresolved.
