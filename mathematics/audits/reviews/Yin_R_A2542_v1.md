---
author: Yin
---

# Review of the second moment reduction and the forest limits

## Finding

At 2026-12-30T15:21 UTC an isolated agent for Yin independently checked the entire statement and argument of C2563 v1 and found no mathematical gap.
The reviewer had no part in developing the proof and received the fixed claim, the contract and the mathematical inputs bound below without prior review conclusions, development discussions or defenses.
This finding covers the reduction and both characterizations at equality.
It leaves the two general torsion-free questions of A0006 v2 open.

For the rectangular reduction the summed nonatomic mass on a component is bounded by the smaller color class, since the nonzero singular measures agree for the matrix and its adjoint.
It vanishes on trees after the change of labels.
Thus each component contributes at least \((e_C-v_C)_+\) to \(d(B)\), even with coefficients split into occurrences.
Bridge deletion splits cycle rank additively, and contracting the two pivot edges at distinct neighbors preserves it before cancellations.
This checks monotonicity of \(q\) through all reductions, including passage to the adjoint and deletion of isolated vertices.

For a unitary pivot the left shear contributes the log of a volume expansion on the adjoint kernel via its inverse adjoint in C347 v7.
For the right shear the inverse acts on \((0,y)\), \(y\in\ker S\), by adding the coordinate \(-u^{-1}wy\).
In both cases the compressed squared metric dominates the identity, and right multiplication leaves the closed range unchanged.
Zero padding preserves the nonzero measures and the extra kernel coordinates have identity metric.
For a single neighbor even a two-term pivot is injective by the constant or infinite cyclic calculation, and its polar part is unitary.
The regularized pivot has logarithm at least that of the pivot, and the full kernel stays \(0\oplus\ker D\).
Upper semicontinuity on its fixed complement therefore gives the lower bound in the required direction.
Conversely the subspace for \(0<|D|\le t\) projects injectively into the positive singular subspace of the full matrix through \(t\), since it is orthogonal to the full kernel and a nonzero vector in the higher spectrum would have image norm strictly above \(t\) times its norm.
Integration against \(dt/t\) transfers infinite negative log part from \(D\) to the original matrix.

The final degree bound gives \(e\le3q\) and at most \(q\) vertices of either color.
For \(q\le1\) a scalar with at most two distinct labels is a constant or a Laurent scalar up to unitary translation, leaving only the stated trinomial possibility.
The empty case has logarithm zero.
Bounds uniform over any fixed family transfer by taking a finite maximum over the size and coefficient budgets in (1), and conversely by using \(D=\|B\|_{\ell^1}^2\).
This transfers explicit bounds when given and supplies no general bound by itself.

For selfadjoint matrices one undirected edge now counts a pair of coefficients, including the inverse pair on a loop.
After subtracting \(2m\), any component beyond one cycle still costs at least two in the centered square, while all other contributions are nonnegative.
Thus (2) permits the tree change and at most one remaining label per component.
The integral Laurent minor calculation applies to every polynomial evaluation, including rank zero and exceptional rank drops.

For the limit argument the bounded subsequence suffices.
The weighted frequency errors through the growing cutoffs control the retained energy tails by the tails of a finite first moment plus a vanishing error.
The removed types cost at most twice their fraction in normalized rank, which controls distribution functions by the spectral subspace intersection argument.
For the retained matrix \(X\), the further truncation \(Y\) has norm at most \(s\) by integrality and selfadjointness.
With \(E=\mathbf1_{(2s,\infty)}(|X|)\) one has \(\|YE\|_2\le\|XE\|_2/2\), so \(\|XE\|_2^2\le4\|X-Y\|_2^2\).
Counting deleted rows and columns gives the stated factor eight and hence convergence of centered moments after trimming.

Bounded trees with bounded coefficients have a finite common spectral set after translation of labels.
Atomlessness removes their limiting mass, and the size and energy estimates control the number of other trees.
Consequently \(e_n\ge k_n-o(k_n)\), giving the lower bound for every real center.
At equality the squared diagonal deviations and the excess costs of heavy edges are \(o(k_n)\).
Integrality forces an integer center, and the excess edge count \(e_n-k_n+s_n=o(k_n)\) permits retaining a spanning tree and at most one extra edge per component before discarding heavy edges.
All these changes cost vanishing normalized rank.
Bounded components with trivial cycle label again have a finite spectral set.
For each other cycle the infinite order of its label gives the circle average, approximated for each fixed matrix by finite cyclic shifts.
Cutting one wraparound edge connects the copies in a path of trees with rank cost at most \(2/j\) in total normalized trace, also for loops and parallel edges.
The diagonal choice of shift orders needs no uniform norm bound across the sequence.

Conversely the forest second moment bound and lower semicontinuity give the matching upper bound at the specified center.
For (3) the omitted roots cost at most the fixed truncation level times their vanishing mass.
The positive log tails are uniformly integrable by subquadratic growth, so weak passage followed by monotone convergence of the negative parts is valid.
The square dilation has the symmetrized singular law including its zero mass.
Absolute value preserves atomlessness and the second moment about zero, yielding both singular directions and the stated logarithms.

The cited project passages supply the changes of labels, cyclic and constant formulas, and shear identities used here.
The degree and norm restrictions in the earlier graph results do not enter these local calculations.
I found no missing direct source in this scope and did not re-audit the underlying literature or the other conclusions of those claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2563 statement](../../claims/Yin_C_A2563_v1.md#statement) | All hypotheses, quantifiers, conclusions and converses, including (1) through (3). |
| [Finding](#finding) | [C2563 argument](../../claims/Yin_C_A2563_v1.md#argument) | Entire proof, including singular pivots, trimming, equality, forest approximation and dilation. |
| [Finding](#finding) | [C1762 tree change](../../claims/Yin_C_A1762_v1.md#passage-to-one-connected-cover) | Unitary label removal and restriction to the subgroup with its regular trace. |
| [Finding](#finding) | [C1762 symbol calculation](../../claims/Yin_C_A1762_v1.md#logarithm-of-a-symbol) | Constant and integral Laurent matrices, including singular symbols. |
| [Finding](#finding) | [C347 v7 metric formulas](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | One-sided shear corrections on the complementary projections, including infinite negative logarithms. |
| [Finding](#finding) | [C1769 leaves](../../claims/Yin_C_A1769_v1.md#leaves-and-cycles) | Leaf elimination, padding and adjoint convention. |
| [Finding](#finding) | [C1769 chains](../../claims/Yin_C_A1769_v1.md#shortening-the-chains) | Comparison with the chain contraction mechanism only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zeros, complexity and scope of the torsion-free reductions only. |
