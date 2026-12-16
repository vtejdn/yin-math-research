---
author: Yin
---

# Finite logarithmic tests at a fixed rank denominator

## Finding

At 2026-12-16T19:22 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A0825_v1.md#statement) and [argument](../../claims/Yin_C_A0825_v1.md#argument) of C825 at [the initial decision](../../claims/Yin_C_A0825_v1.md#decision-initial), Git blob 146e508b0d90000e6dd5ad9accd3610aa500470a.
The reviewer had no role in developing the proof and received the fixed mathematics, necessary inputs, rules and human requirements without the proposer's discussion or any prior verdict on C825.
The reviewer reported the first findings before consulting the assessment and the review bindings of the supporting Claims.
The proof establishes all the assertions, including the oracle computation for singular matrices.
It reduces the two questions on the specified class and leaves the answers to those questions open.

### Ranks and finite information

The table need not respect the involution.
Full rank of \(UU^*\) gives a right inverse of \(U\) and a left inverse of \(U^*\) in the faithful realization, and the test of a cleared \(UU^*\) gives actual full rank because the ordinary logarithm counts the kernel.
Complementarity and domination fix both idempotent ranks.
Bordering a scalar expression preserves the grid up to an integer, so every nonzero element of the \(e\)-corner has rank \(1/L\) and becomes a unit after adjoining \(1-e\).
Thus compression preserves table rank and an invertible \(a\)-square corner minor gives a full ordinary matrix by filling its complement.
Testing it forces actual rank \(a/L\) for the minor and hence agreement on every indicated subgroup, including the zero case by domination.
C823 now applies to the whole group.

The moment bounds approach regular rank from below and the ordinary logarithm from above, including at a kernel.
Together with finite witnesses for finite abelianization these detect every strict violation.
The resulting closed space has a unique table over each marking in its image.
Distinct values of a fixed coordinate have disjoint compact images, so a finite word window separates them and finite forbidden covers certify the exclusions even for empty cylinders.

### Affiliated coefficients and the two cases for the subgroup

In a fixed branch all inverse decisions and equalities reduce by full pivots to finite matrix ranks.
For a nonzero corner value, clearing the pivot and the full matrix of its complementary filling costs exactly the matrix size times the logarithm of the multiplier.
Both matrices are injective, and their inverse costs follow by reciprocal spectral integration.
The Schur complement and the last inverse entry then give both bounds in (5), multiplying the trace by \(L\) on restriction to the corner.
The supplied conjugate words put \(xx^*\) over \(P\) even for the outer factor whose group word may lie outside \(J\).
Its two logarithmic costs are twice those of \(x\) by polar decomposition.

The extra pair of tests on \(J\) covers finite abelianization without any need to decide it in advance.
Otherwise a surjection onto \(\mathbb Z\) kills \(P\).
Products and inverses of the displayed homogeneous terms have the prescribed degrees because conjugation preserves \(D_K\) and \(x^*x\) is invertible in \(eD_K e\).
Since the degrees on the generators span \(\mathbb Z\), the supplied terms and their inverses give a product of degree one.
It normalizes the fixed division subring and both it and its inverse have finite positive logarithmic part.
Thus the circle action and normalized trace meet C824's hypotheses.
Strict ordering in each sum of (8) makes (9) the leading term, with the denominator inverted on the left.
The child bounds give the required lower logarithms for the output and every inverse input with multiplicities.
C824's integer estimate uses no cost for the chosen degree-one product.

### Existence, extraction and consequences

At a single marking C823 yields the crossed product over \(Q\).
For an ordered quotient of \(H\), clearing the finitely many affiliated coefficients on the left by the indicated unit preserves relations and puts them on disjoint Fourier cosets.
This gives independence over the kernel division ring.
The spaces of left multiples by sums supported in a box each have left dimension \(n^s\) by injectivity of right multiplication.
They intersect nontrivially since \(2n^s>(n+C)^s\) eventually, giving left fractions in the generated division ring.
Rational separation realizes the finitely many strict comparisons simultaneously in a cyclic quotient that still kills all zero degrees.

The corresponding kernel division ring is regular and conjugation by a lift preserves it.
Common denominators identify the fractions in the skew series field, preserving inverse-or-zero evaluation and least trees.
In Proposition 5.1 all smaller nonzero values are units here.
Equality for an output term would put the primitive minimizing expression in the kernel expressions times a single lift, forcing its source into the kernel by Theorem 4.4(iii).
This contradicts projection onto \(H\).
Inverse inputs already have smaller trees and need only the weak inequality.
Enlarging to \(Q\) cannot raise the minima, and trivial projected source gives a single homogeneous term.

Compactness first supplies finitely many order pieces and then finitely many true relators excluding the uncovered signs.
Directedness permits one \(P\) to contain their lifted values, all coefficient data and all required conjugates.
The rewritten equalities and child domains persist on a common clopen neighborhood.
Every homomorphism from the resulting \(J\) to \(\mathbb Z\) at a neighboring marking still kills the recorded words in \(P\).
The argument requires no continuity of the subgroup \(N\).
Finite forbidden covers certify all domain checks, and retaining their test labels together with the explicit matrix tests makes the same finite tree sound on an actual passing table outside the original compact set.
Enumeration therefore terminates without computing a minimal expression.

For the final minor the inverse entry bounds add with the sum estimate, and complementary filling contributes only singular values one.
The inverse cost in the original trace is \(H_e(T^{-1})/L\).
C823 bounds the positive small-value integral up to scale \(c\), with at most \(a\log c\) above one.
Rank zero contributes zero.
Failure of subsequence extraction would give eventual bounds test by test and hence a common tail for the finite list, a contradiction even for a constant sequence.
Right cosets preserve the spectral law, and C820 preserves the complex grid after adjoining the fixed free factor.
Its cyclic subgroup and the averaging projections give the exact least common multiple, with the empty tuple covering \(L=1\).
Individual tests can be bounded separately at one marking, whereas a uniform loss applies to the finitely many signed templates because evaluation only decreases the coefficient sum.

### Source checks

The stated dependencies suffice.
I checked the cited project results at their used interfaces and accepted their established proofs.
I checked [Hungerford, II.2.1, printed p. 76](../../literature/pdf/Hun74.pdf#page=102) for the free abelian image and cyclic quotient and [HS07, author edition, pp. 3–4](../../literature/pdf/HS07--author.pdf#page=3) for Definition 2.1 and the reciprocal-law proof of Lemma 2.3.
I checked [JZLA20, arXiv v4, pp. 21–23](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=21) and [pp. 25–29](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=25), including the induction with the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections).
Only the upper bound in Lemma 4.3(x) is needed.
I accepted the cited combinatorial results at statement depth without rechecking their earlier proofs.
I found no outstanding source issue for this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0825_v1.md#statement) | All three bounded-row assertions and both class reductions, including effectiveness and the least common multiple. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0825_v1.md#argument) | Entire proof from table realization through certificate soundness, local existence, extraction, the matrix and sequence arguments and the free product. |
| [Finding](#finding) | [C823](../../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row) | Directed union, rank comparison, crossed product, positive spectrum and fixed row. |
| [Finding](#finding) | [C824](../../claims/Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | Graded corner hypotheses and both quantitative bounds. |
| [Finding](#finding) | [C816](../../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Moments, enumeration and retention of test labels. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Faithful realization, bordered ranks and minimal expressions. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Inverse integrability, reciprocal law and trace conventions. |
| [Finding](#finding) | [C514](../../claims/Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Signs, left fractions and cyclic comparison. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Primitive normalization and strict complexity decrease. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3 and Theorem 4.4 for homogeneous units. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 in the skew series field. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on finitely generated abelian groups. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Complex rank grid under free products. |
