---
author: Yin
---

# Comparison of Sylvester ranks under cyclic extension

## Finding

At 2026-12-16T17:59 UTC an isolated agent for Yin independently checked the complete [initial claim](../../claims/Yin_C_A0814_v1.md#decision-initial) at Git blob `476959d1a3691caeb7d1f4dccfae64857d5d8691`.
The reviewer took no part in developing the argument and received the fixed mathematics, its necessary inputs, rules and scope without development discussion or defenses.
The reviewer formed and reported the first findings before reading the assessment and then completed the source checks.
The proof establishes equality and integrality, maximality among all Sylvester ranks in the locally indicable case, and the finite test.
Applications still require the hypotheses on subgroups with finite abelianization, and maximality leaves universality open.

### Realizations and rank comparison

I accept [Li21, arXiv v2, Theorem 8.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=28) at statement and applicability depth.
Under [Theorem 2.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=4), right multiplication by a full square matrix has the ranks of both free identity maps, exactly the condition for extension to the nonzero universal localization.
The block denominator in the product formula gives the mixed term \(B_1D_1^{-1}C_1B_2D_2^{-1}C_2\) with positive sign.
The triangular bound makes that denominator full.
This verifies the required fraction construction directly, consistent with [Li21, Theorem 8.3](../../literature/pdf/Li21--arxiv-v2.pdf#page=27).
Eliminating the denominator in the bordered matrix proves the asserted rank difference and makes the full square case invertible.
Entrywise rank-zero changes preserve every matrix rank, so the faithful quotient retains the full-matrix property.

The truncations in (4) multiply exactly, and the split at any input length gives superadditivity.
The block argument proves that the bounded normalized ranks converge to their supremum, as in [Fekete's lemma in Zui19, arXiv v2, Section 1.1](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1).
For first nonzero degree \(j\), the shifted triangular submatrix gives limiting rank at least the positive rank of the coefficient.
Shifting by one loses only a bounded number of columns.
Consequently the Laurent rank gives an embedding after the second localization and quotient, and constant units are reflected by preservation of scalar rank.
With the old lift denoted by \(u\), the block in (3) is \(u^i C_{j-i}u^{j-i}u^{-j}\), in agreement with [JZLA20, arXiv v4, Section 3.1](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=12).
Translation by one is invertible on both finite polynomial spaces of lengths \(n\) and \(n+d\).
The translated matrix has a submatrix of rank at least \(n p(X)\), while deletion in the original matrix costs at most \(d\) times the output width.
This proves (5) even for nonregular coefficients.

For a common fraction, comparison on the bordered matrix compares the scalar ranks since the denominator contributes equally.
Thus the lower scalar rank being one decides a successful inversion in the product, and positivity of the upper rank decides nonvanishing.
Induction through the operations keeps the same zero substitutions for failed inversions when the lower rank is fixed and the upper rank increases.
Every subgroup of \(H\) with finite abelianization maps trivially to the cyclic quotient, so its two restrictions are unchanged.
These facts justify the simultaneous minimum over all allowed realizations, including the new pair.

### Coefficient induction and conclusions

I checked the [tree and source rules](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=20) on pp. 20–24 and the adaptation of [Proposition 5.1](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=25) on pp. 25–29.
The change of variable \(t=uz\) identifies the two series rings degree by degree.
Reflection of constant units gives the required equality of coefficient division closures at every inversion stage, and conjugation preserves that closure in both directions.
These supply the interfaces used in place of regularity.

For an arbitrary minimizing expression, strict monotonicity forces its nonzero constituents in each split to minimize their values.
Equality for a sum coefficient requires equality for both summands in that degree.
For a product, a nonzero coefficient involves only finitely many pairs.
If no pair attains both largest-child bounds, the maximum of the logarithms of their product trees is strictly below the logarithm of the original word's tree.
For a pair attaining both, width one forces the full trees, so induction places both original expressions in the required homogeneous classes.
For an inverse, the leading coefficient is a unit by minimality and division closure.
If the leading term has the operand's tree, induction and the [corrected skew inverse](../literature/JZLA20/Yin_U001.md#source-corrections) give the homogeneous conclusion.
Otherwise each finite expression for a geometric inverse coefficient constructed in the proof has twice iterated logarithm strictly below the operand's tree, by Lemma 4.3(ix)–(xii).
This gives strict decrease and covers every minimizing expression in the equality case of (6).

In the finite-abelianization case the common integral scalar rank of a nonzero witness must be one.
In the other case equality in (6) for the witness would put its primitive source over the kernel by Theorem 4.4(iii), contradicting surjectivity onto the cyclic quotient.
The leading term is therefore a unit, and geometric inversion works in the embedded series ring.
Elimination in the resulting diagonal division ring gives the same integral rank in both coordinates on all rectangular matrices.
For the finite test, a finite collection of closed constraints admits a common tolerance given by the smallest \(1/n\) involved.
Failure of (2) would thus give the finite intersection property, and [Keh25, Proposition 1.21 and Theorem 1.22](../../literature/pdf/Keh25.pdf#page=7) apply to the product of nonempty compact rank intervals.

### Source scope

I found no unresolved source dependency.
I accepted the established rank, tree, source and compactness results at their stated interfaces without re-auditing their original proofs.
I checked the [earlier analytic reduction](../../claims/Yin_C_A0513_v1.md#statement) and JZLA20 [Sections 7.1–7.2](../literature/JZLA20/Yin_U001.md#approximation-proof) and [Section 8](../literature/JZLA20/Yin_U001.md#universality) as comparisons and motivation.
The new deductions require neither an analytic realization nor a regular or division envelope for the upper rank.
This finding covers the claim alone and does not certify completion of either torsion-free group question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0814_v1.md#statement) | All crossed products, both rank hypotheses, equality and integrality, the locally indicable consequence and finite test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0814_v1.md#argument) | Complete realization, Laurent comparison, common rational expressions, simultaneous descent including all cases of (6), elimination and compactness, with source interfaces. |
