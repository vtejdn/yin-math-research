---
author: Yin
---
# Independence with arbitrary series on a subgroup

## Finding

At 2026-12-23T18:23 UTC I independently checked the full [proposal](../../claims/Yin_C_A1458_v1.md#decision-initial) for Yin in an isolated agent context.
I had no role in its development and received the fixed proposal, its mathematical prerequisites and applicable rules without proposer discussion, defenses or prior findings on this submission.
I find the injectivity assertion, the coset and interval conclusions and both assertions on finite row systems proved under the stated hypotheses.

### Reduction and degree separation

The right action restricts to the subgroup action, so the map is balanced.
Both the order condition and Hughes-freeness pass to subgroups, as required for minimization over all nested pairs.
The multiset order is well founded by the stated ordinal comparison.
Zero subexpressions of a nonzero value can be pruned without increasing the tree, and eliminating a left dependence removes an entire tree since only the series coefficients change.
Balancing by the leading labels and applying a common right unit preserve independence and complexity.
Projection to \(P\) commutes with the \(D_P\)-action and retains the nonzero coefficient at \(1\) in each input.
Together with independence over \(D_A\) this excludes \(P=1\).

Each degree slice in \(A\) translates on the right to a series on \(C\).
At fixed \(s\) the possible shifts \(s-\lambda\) are bounded below by \(s\), so the expansion on the division ring side makes (5) finite even for dense degree groups.
Its image is the degree \(s\) slice of (4).
Every entry with multiple formal degrees contributes only strictly smaller trees, including when cancellation leaves just one actual degree.
An entry with one formal degree contributes at most once without increase.
Thus if any entry has multiple formal degrees the multiset strictly decreases, and minimality for the pair \(C\le P\) forces \(Z_s=0\).
If every entry has one formal degree, the identity label and a generator of nonzero degree ensure distinct degrees.
At the maximum only a proper subset survives, with nonzero degree-zero series coefficients.
Extending the corresponding \(d_i\) to a left \(D_C\)-basis detects a nonzero tensor, contradicting minimality.

### Clearing the denominator

The common right multiple property gives one right denominator for the finite list.
Convolution with its finite expansion gives (6) in the algebraic tensor product.
Right multiplication by this nonzero denominator preserves left independence.
As \(C\) is normal in \(A\) and \(K\) in \(P\), left multiplication by \(t_\mu\) transports the basis of \(D_K\) semilinearly over \(D_C\), giving (7) after right translation by \(u_\delta\).
Only finitely many columns occur in (8).

For \(\lambda+\nu=\mu\), the left coordinate contributed by \(t_\lambda a_{i,\nu}t_\nu\) is
\[
  (t_\lambda a_{i,\nu}t_\lambda^{-1})(t_\lambda t_\nu t_\mu^{-1})\in D_C .
\]
This accounts for arbitrary choices of lifts.
Applying the extended coordinate functional in (6) moves this coefficient to the right of \(\epsilon_{i,\lambda}\) by balancing.
Translation by \(t_\mu\) recovers exactly the slice of (9), including when \(\Lambda=0\).
Thus (9) holds on all of \(A\) without any infinite tensor sum.
A left dependence among the matrix rows would annihilate the column of the \(q_i\) in (8).
Full row rank gives the required right inverse over \(D_A\), contradicting the nonzero leading coefficients.

### Consequences and sources

Right translation back from each \(Ht_i\) preserves the support condition.
The right linear functional fixing \(1\) recovers the coefficients in \(D_H\), and disjointness recovers each series, including zero components.
The interval assertion applies this reasoning to the rational element for the cut.
For a finite system only finitely many right basis vectors occur in the inputs.
Their tensor coordinates separate the row with right side \(b\) from the homogeneous rows, and associativity proves the converse for homogeneous sums.

I found no missing source input.
I checked the cited arguments and used the existing source checks in [R1407](Yin_R_A1407_v1.md#orders-and-representation) and [R1387](Yin_R_A1387_v1.md#coefficients-and-formal-labels) with the recorded [Gräter action](../literature/Gra20/Yin_U001.md#identification-over-the-group-algebra) and [tree rules](../literature/JZLA20/Yin_U001.md#rational-complexity).
I did not re-audit the original source proofs.
The two-sided degree calculation in C1432 supplies the precedent.
C1457 illustrates the use of rationality on cosets, but assumes a Conradian restriction only on designated subgroups.
The present conclusion requires the stated order condition on its ambient group and does not by itself cover that entire application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1458_v1.md#statement) | All group, field and order hypotheses, injectivity, finite coset and interval restrictions and finite row systems. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1458_v1.md#argument) | Whole proof from minimality through (3)–(9), coefficient recovery and both row assertions. |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Restricted actions, projections, real characters, right fractions, expansions, tree descent and interval cuts. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Formal labels, well-founded order, multiplication by units and subgroup restriction. |
| [Finding](#finding) | [C1432](../../claims/Yin_C_A1432_v1.md#decision-reviewed-double-cosets) | Comparison with separation by degree and finite denominators for two rational endpoints. |
| [Finding](#finding) | [C1457](../../claims/Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) | Role of right coset identities in the scalar calculation and scope of its order hypothesis. |
