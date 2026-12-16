---
author: Yin
---

# Full recovery and the projected inverse for a rank-one channel

## Finding

At 2026-12-16T03:36 UTC a separate Codex reviewer outside proof development independently checked the statement and complete argument of [Yin_C_F0524_v1](../../claims/Yin_C_F0524_v1.md#statement) as submitted on 2026-12-16.
The reviewer used the candidate, its necessary mathematical inputs, the Task and applicable rules, without prior review conclusions, development dialogue or proposer defenses.
The argument establishes (1)–(3) at the stated scope, including repeated singular values, arbitrary cross-size coupling and the fixed-point assertion.
The review found no mathematical gap or missing substantive source in these steps.
It checks the input interfaces and the parts of the ordered comparison proof used here, without reauditing the entire preceding chain or assessing Task completion.

### Normalization and heights

Invertible changes of source and target preserve the expansion inequalities by transporting the tested subspaces and their image spans.
The assertions concern the resulting normalized matrices.
Hermitian reflection puts the ranges of the correction and its adjoint in the required site range tensored with the channel space, even for a complex deterministic change of the principal block.
That change affects only scalar coefficients in the bordered determinants.
When the eliminated set is empty these reduce to ordinary minors.
Field invertibility gives a nonzero minor vector at every required order and leaves only isolated singularities on regular charts.

At the enlarged grid scale the oscillation integral divided by \(w\) costs \(O(n^{-11/10000})\) per order.
The factor \(O(b^{61})\) covers the orders and the relative area test by bounded overlap.
Exterior norms introduce at most \(O_q(b^2)\) in the logarithms, and the ratio for orders \(N-j,N-j+1\) is \(1/s_j\).
Thus (4) selects every required score since \(w=o(g)\).
The pivot columns and residuals extend by the respective bordered minors, giving (5) even when the unscaled Schur complement has poles.
The nonpivot rows give \(s_{\min}(Z)\ge |p|\), and submean at the witness bounds the relative area where \(|p|<e^{-g/4}\) by \(O(w/g)\).

### Conditional comparisons and recovery

Revealing the data for \(A,T,V_0\) successively leaves a product of marks on eligible interior edges and freezes the correction in both orientations.
The [single-color mark representation](../../claims/Yin_C_F0441_v1.md#statement) supplies the cut bound and reciprocal weight bound \(3n\).
At the pivot witness the normalized transpose column has residual at most \(e^{-t+3w}\), so visibility gives (6) at enough centers.
Equality of binary labels suffices for [ordered packets](../../claims/Yin_C_F0497_v1.md#statement), even though scores and witnesses can change with the member.
In particular both alternatives retain (6) at their center.

The first channel of \(Z'a_i\) vanishes at \(i\), killing the reflected column exactly.
The two residual terms in (7) cost at most \(2e^{-t+3w}\) using the ordering.
For each alternative, a disk of radius \(4R\) about its own witness contains \(2D_1\) and lies in \(D^+\) eventually.
Submean bounds the integral of the nonnegative deficit there by \(O(wR^2)\).
On each disk of radius \(R\) about a point of \(D_1\), this controls the mean logarithmic loss in dividing (7), including isolated zeros.
Subtraction and weight division then cost \(O(w)+O(\log n)<g\) in the exponent.
The direction \(a_i\) stays fixed across changes at the center for each pair.

With \(J=\varnothing\) and \(\sigma=t-g\ge n/(4b^3)\), the pair passes both residual tests and has norm at most \(e^g\).
Where the pivot passes, the orthonormalized residual is below \(e^{-b^4}\), and every unit functional on the directions corresponds to a combination of the original columns of norm at least \(e^{-g/4}\).
Visibility therefore supplies the spread needed for [recovery on the leaves](../../claims/Yin_C_F0522_v1.md#statement).
The [partial observation bound](../../claims/Yin_C_F0495_v1.md#statement) applied in the first copy lifts both coordinates with common axes and additional dimension \(O(n^{14/100})\) per pair.
The transpose uses the conjugate range and reversed weights.
No random response labels or nonempty residual sources are required.

### Transfer and singular subspaces

One can project each additional space off the coordinate axes before rational approximation, keeping its dimension bound.
The uniform column bound gives the stated slack, and countable choices and area integration make the implication measurable in the original arrays.
Only failure of the implication on eligible data needs the conditional \(n^{-20}\) bound.
It is summable over the grid and indices, while the array tests hold eventually under the original coupling.
The additional dimension \(O(n^{16/100}h^3)\) and relative exceptional area \(O(h^3(n^{-\rho}+w/g))\) are respectively \(o(n)\) and \(o(1)\).
Every column belongs to a pair even for \(j=2\), and the coefficient cost \(e^{g/4}\) on the whole span fits the slack \(n/b^4\).
At one fixed regular point the witness and division tests use point values, with no loss of area.

For any nested singular flag, if \(s_{\min}(\Pi_j|_U)<1/2\) then some unit vector in the recovered space has norm above \(1/2\) outside the flag space.
This forces \(s_{j+1}\le 2E/a_j\), hence \(c_j\le 2E c_{j+1}\).
Otherwise the projection has a right inverse of norm at most two, and the complement in the inverse expansion costs at most \(\sum_{i=j+1}^h c_i+a_{h+1}\).
The ordinary tail starts the descent, and \(h\log(2E(h+2))=o(n/b^2)\) for fixed \(q\).
Thus the estimate is uniform over the allowed basis choices.
The first term uses both bounds at index two, giving \(a_1e^{2n/b^2}/a_2^2\), while one projection suffices on indices two through \(h\).
Together with the tail this yields (3), leaving the possible first loss explicit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0524_v1.md#statement) | Normalized rank-one assumptions, deterministic principal change, full dimensions, both singular flags and projected inverse in area and at one point. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0524_v1.md#heights) | Complete argument beginning with the common grid, bordered determinants and score estimates. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0524_v1.md#columns) | Pivot witnesses, conditional ordering, reflected changes, analytic division and recovery of each pair. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0524_v1.md#transfer) | Measurability, summability, common spaces, dimensions, area and point specialization. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0524_v1.md#projection) | Descent without a gap and two-sided inverse bound. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Visibility, tail, revealed data and both correction ranges. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Compatibility of the deterministic principal perturbation with the ordinary estimates. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_F0504_v1.md#statement) | Dimension comparison at rank one. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input conditions and scope of the application only. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0523_v1.md#selection) | Binary equality, score order, common pool, weight conventions and failure probability. |
| [Finding](#finding) | [Array tests](../../claims/Yin_C_F0523_v1.md#statement) | Site choices, common axes, visibility and Borel tests in both orientations. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Determinant extensions and adjacent exterior orders. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integrated estimate (4) for the maximum norm on the enlarged grid. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0435_v1.md#pivot) | Adjugate identities for columns and residuals. |
| [Finding](#finding) | [Pair recovery](../../claims/Yin_C_F0523_v1.md#recovery) | Wedge and residual tests on disks and at a point with no sources. |
| [Finding](#finding) | [Site proof](../../claims/Yin_C_F0523_v1.md#proof) | Choice before interior marks and use of first-copy observations. |
| [Finding](#finding) | [Packet proof](../../claims/Yin_C_F0523_v1.md#packets) | Specialization to deterministic binary labels and many centers. |
| [Finding](#finding) | [Recovery proof](../../claims/Yin_C_F0523_v1.md#wedge) | Spread, fixed leaf spaces and dimension accounting for two small residuals. |
