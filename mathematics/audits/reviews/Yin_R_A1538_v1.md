---
author: Yin
---

# Independent review of leading terms for moving integral degrees

## Finding

At 2026-12-24T04:53 UTC an isolated agent outside proof development reviewed the complete statement and argument of [C1578 v1 through its initial decision](../../claims/Yin_C_A1578_v1.md#decision-initial) for Yin.
The reviewer read the proposal and then the cited mathematical inputs at the scopes below, without proposer discussion, defenses or prior findings on the submission.
The argument establishes (1) and the stated conclusions under (2), including (3) with one fixed expression.
I found no mathematical gap.

### Transfer of rank

For \(k>d\), the difference between the two multiplication matrices factors through the last \(d\) input blocks.
Its rank is at most \(d\) times the input dimension times the trace of the identity.
The Fourier matrices are scalar, and each summand after diagonalization has the rank at \(1\) by trace invariance, even after a common Laurent shift.
The superadditive truncation argument of C814 works with the given finite trace scale.
For a first nonzero coefficient at \(j\geq 0\), the triangular submatrix of length \(k-j\) proves the required lower bound after passage to the limit.

The polynomial block formulas of C1437 only use the Schur complement identities here.
They preserve homogeneity at each exponent, including the constant extraction vectors at an inverse.
The old bordered matrix becomes the new pivot, so its formal invertibility gives full rank at \(1\) before the corresponding actual inversion is needed.
A square matrix over \(U\) of full trace rank has both supports equal to the identity by polar decomposition and faithfulness, hence has an affiliated inverse.
Subtracting the pivot rank gives (1) also for a singular output.

### Order of the inductions

In positive rank the largest generator magnitude gives a bounded ratio for every fixed degree and maps to \(1\) under \(\lambda\).
Thus restriction to \(J\) lowers abelian rank, preserves the fine kernel and inherits (2) over \(D_J\).
The box calculation is left linear even for twisted multiplication because the unknown coefficients occur on the left.
Clearing denominators supported in \(\Gamma_0\) separates distinct cosets in \(\Gamma\), giving the required independence over \(D_J\).
The resulting fraction embedding works also for dense \(\Lambda\), since every nonempty positive tail in the stated series ring has a positive minimum.

At fixed rank, all eligible expressions of one coarse degree are handled first.
The restriction in C1431 preserves invertibility in both directions by multiplication with units.
Translation preserves the distinction of fine degrees at \(T_*\), and restoring the right factor preserves the strict tree bound for the leading expression.
At rank zero only smaller trees qualify.

For multiple coarse degrees the induction on inverse nesting applies to the operand, whose tree is strictly smaller.
A coefficient expression may have the same inverse depth as the inverse being expanded.
Its labels have one coarse degree, so the preceding rank step already applies to it.
In a distributed word a single-degree factor alongside a multiple-degree inverse has strictly smaller tree than the word.
A single-degree word in a multiple-degree sum is a proper summand.
Thus no zero expression at \(T_*\) needs to be discarded.

For inversion, \(\log^2 T(c_v^{-1})=T(c_v)<T(a)\), and the same strict upper bound holds for the twice iterated logarithms of the higher terms.
The maximum rule preserves it before testing any combined coefficient for zero.
For words the original factors have one child each, so strict tree decrease in one factor strictly lowers the largest child of every contributing product and hence of their sum.
For sums equality would require contributions without decrease from every word at that same degree.
These checks use the trees of written expressions throughout.

### Order bounds and zeros

At each degree the formulas collect a fixed finite set of contributions, so increasing a cutoff retains the same leading coefficient expression.
If the iterated factor in the geometric identity has lower order bound of real image \(\delta>0\), the tail starting at power \(N\) has lower bound of image \(N\delta-v\).
One can take \(N\) large enough for both expansions, using also the positive gap in the real series when its tail is nonempty.
The order bounds of the other factors give the stated product cutoffs.
Only finitely many site conditions are needed for each comparison.

At the first surviving real degree the strict remainder bound preserves the fine leading term supplied by restriction.
For a zero of tree strictly below \(T_*\), (2) gives actual sitewise vanishing on a set in the ultrafilter, and (1) then gives exact formal vanishing even beyond all fixed real cutoffs.
No vanishing conclusion at the top tree or Task completion is covered.
The source check used the recorded JZLA20 section for the tree rules and the direct child-list calculations in C1431.
It did not re-audit the original source or the introductory comparison of methods.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1578_v1.md#statement) | Single action and moving actions, including the strict tree and zero qualifications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1578_v1.md#argument) | Entire proof of rank transfer, successive restrictions, finite expansions, tree bounds and sitewise conclusions. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#a-laurent-series-realization) | Truncation rank (4), shifts and faithfulness. |
| [Finding](#finding) | [C1437](../../claims/Yin_C_A1437_v1.md#keeping-formal-operations-and-evaluations-together) | Schur block formulas and the inverse pivot. |
| [Finding](#finding) | [C1431 restriction](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) | Tree and label operations, distribution and restriction by homogeneous units. |
| [Finding](#finding) | [C1431 coefficients](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) | Descent in inverse, word and sum coefficients. |
| [Finding](#finding) | [JZLA20 U1](../literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4 tree order and operations as recorded in the source unit. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#the-algebra-at-a-nonterminal-tuple) | Left common multiples, fractions and separation after clearing denominators. |
