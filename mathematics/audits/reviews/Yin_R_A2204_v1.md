---
author: Yin
---

# Three-column determinant bounds from the subgroup of ratios

## Finding

At 2026-12-29T03:46 UTC an isolated agent who took no part in developing the proof independently checked [C2239 through its initial decision](../../claims/Yin_C_A2239_v1.md#decision-initial), Git blob `b9616c48e91f8b44582a6e1b047a5a541d6d968e`.
The reviewer read the proposal first, then the indicated fixed inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without proposer discussions, defenses or prior review findings.
The entire argument passes for finite selections of \(N\) rows, including the equivalent group condition and both applications to C2236.

**Normalization and full logarithms.**
Left row factors cancel from each ratio, and the two column factors act on every ratio of that pair by the same bijection.
Changing base multiplies column \(c\) on the right by \(u_{i'c}^{-1}\), with the old base row recovering this multiplier, so the generated group is unchanged.
After a scalar pivot the full logarithm of a two by two block reduces to that of the difference of the two coefficient products, one multiplied by a nonidentity label.
Its infinite order gives the circle integral in the proof, finite even for equal moduli since the logarithmic singularity is integrable.
Restoring the three positive row scales adds their log sum by multiplicativity with the summed trace.
For the original rows \(Y^*Y\ge M^*M\), so trace comparison after positive regularization and passage down to zero give (3).
Boundedness controls the positive parts, and finiteness excludes a kernel by faithfulness.

**A character.**
The chosen nonzero height and the normalized base row and column give a rectangle of nonzero alternating sum.
The two parity totals agree, so three maxima and three minima would require splitting the three maxima equally between the parities.
If exactly two permutations maximize and both have the same parity, subtracting twice the maximum from the common total puts the remaining value of that parity below each opposite value.
Negation therefore permits a unique maximum or two maxima differing by a transposition.
Removing nonpositive cycles gives finite maximal path weights and hence the claimed shifts.
Every nontrivial cycle of retained edges gives another maximum, leaving at most one two by two diagonal block.
The diagonal blocks are units by the preceding estimate, so shears over the logarithmic ring suffice.
The shifted degree-zero matrix is a unit already over the kernel by trace restriction, exactly the hypothesis for C513 (2) with reversed height.

**Equal images.**
After rebasing, nontriviality supplies a third row with a label outside the kernel.
Two distinct images there generate an infinite cyclic group since one is the identity.
For three distinct images the two column replacements give \(\ell(D)+\ell(P_c)\ge0\) by clearing the replaced column of \(D^{-1}D'\) with the other identity column.
Thus each \(P_c\) and its inverse belong to the logarithmic ring over the kernel, also for \(P_3=1\).
Conjugating by the third-row labels preserves this ring and trace.
The three distinct degrees therefore meet C1503 (1) with minimum logarithm at least \(-\ell(D)\), which cancels the pivot cost.
For \(N>2n^2\) three rows share a right coset pair, so the rebased labels lie in \(J\) even without normality.
Their image either supplies a character by local indicability or gives coincident rows for the original nontrivial map.

**Virtually cyclic images.**
The centralizer of the normal cyclic core has index at most two, and the sum of exponents on its cosets modulo the core sends the generator to the positive number of cosets.
Conversely the finite-index kernel is finitely generated, so the commuting involutions on its nonzero rational character space give a common eigencharacter scalable to integers.
Reindexing the first summand in the cocycle calculation by \(f\mapsto\bar h f\) gives \(w(g)\), and the second contributes \(\chi(g)w(h)\).
On the kernel the two signs cancel, giving \([H:K]\varphi\) and infinite translation image.

Nine rows ensure three with one sign pair.
After rebasing they either supply a character or have trivial images.
Centering at the chosen reflection subtracts its displacement from all reflection displacements, which then belong to the translation subgroup.
Both representatives have displacement zero, giving \(s w(g)\) in (4), and right translations identify the two trace diagonals, giving exactly twice the original logarithm.
The extra cyclic factor realizes rational shifts with an onto integer character and preserves the original spectral laws.
For the mixed row the two strict inequalities are \(u+x_1>b+x_2\) and \(-v+x_2>-b+x_1\), giving one singleton in each input sign.
In the remaining case the first column forces all translations to be trivial, so a single reflection displacement throughout would generate at most two isometries.
With \(b_2<x_+-x_-<b_1\) both copies of the first row use the negative input sign and both of the second use the positive sign.
Their respective complementary supports have sizes one and two.
In either construction the two by two blocks left after pivoting preserve distinct ratios by common right conjugation on each input sign.

**Applications and sources.**
In either C2236 array an injective three-row square already has rank three, unchanged by a later row with the same block representation.
C2236 (5) forces divergent omitted-zero logarithm, contradicting (3) since injectivity makes the logarithms agree.
This needs no integrality of ranks.
C2083 concerns eventual factorization of successive signs, a hypothesis absent here.
The cited fixed inputs cover the substantive uses inspected, with no additional unresolved source identified.
The review takes those inputs at their stated scopes without reauditing their underlying sources or assessing completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2239_v1.md#statement) | All three sufficient conditions, quantitative bound, group equivalence and exclusions for finite selections in both arrays. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2239_v1.md#argument) | Whole proof including normalization, extremal matchings, Schur complement, integer action, both sign cases and rank comparison. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, unit criterion, multiplicativity, shears and the height-zero estimate (2). |
| [Finding](#finding) | [C1503](../../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) | Three homogeneous units of distinct degrees in (1), subgroup inheritance and the locally indicable case of index at most five. |
| [Finding](#finding) | [C2236](../../claims/Yin_C_A2236_v1.md#decision-reviewed-common-band) | Distinct ratios, common representation (4) and the tail implication (5) for both arrays. |
| [Finding](#finding) | [C2083](../../claims/Yin_C_A2083_v1.md#decision-reviewed-interval-loss) | Comparison only with the eventual sign factorization hypothesis for a virtually cyclic quotient. |
