---
author: Yin
---

# Independent review of simultaneous cut matchings and triangular selections

## Finding

At 2026-12-29T21:59 UTC I found the full statement and argument of [C2465 v1](../../claims/Yin_C_A2465_v1.md#statement) mathematically sound through its initial decision, Git blob `66bb286dbee988d17c51145e72d657eed1bb5cd0`.
I reviewed the proposal as a separate agent with no role in its development, using the fixed proof and the inputs below without proposer discussion, defenses or prior findings.
I checked the relevant arguments of the cited Claims and compared the conclusion with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The sign conclusion concerns the stated rank approximation and kernel hypothesis only.
It leaves the general determinant questions open.

### Matching all cuts

For a fixed size bound, the required inclusions and exclusions for a nontrivial component are finite nonempty lists.
Their last inclusion and first exclusion determine a unique interval, even in a dense order.
The component and its boundary lie in a bounded neighborhood of each of its sites.
Thus charges per site are bounded, the prices in C512 (6) can be clipped, and both the weights and changes are integrable.
The weak compactness and separation proof of (6) works on the joint graph and order law because the finitely many shifts act isometrically and the weights are bounded.
Its cycle assumptions play no part in this step.

Before a column leaves, every component charged to an adjacent earlier row has contained that edge.
Subtracting those charges and the row bit from the price inequality gives (5) with the indicated sign.
I checked the changes of minimum cost on the finite union of affected components.
With a distinct indeterminate per edge, any minor having a perfect matching contains an uncancelled monomial.
This is the generic scalar interpretation, with no inference about repeated coefficients.
An old minimizing row basis extends by the entering row at gain one and still works at gain zero.
At loss zero, projection is injective on the old span.
At loss one, discarding the row paired to the departing column costs at most \(p_c-d_c\) in the change by (5).
Each new charge lowers every maximum matching cost by exactly \(\nu(F)\).
The resulting value is constant until destruction, so transporting these bounded signed values cancels all expected changes and gives the lower bound (4).
The opposite bound counts the two endpoint capacities and the fractional capacity of each component separately.

Reflection balances the two sides at the same number of types, and the added edges fill every degree to \(a\).
In C512's short path estimate the limiting unmatched row density is zero since \(1/a\) on each named copy saturates every site.
The column density agrees by transport.
Compactness of the joint laws therefore gives a perfect matching almost surely at all sites, retaining the prescribed data.
Repeating with earlier choices included gives a partition into matchings.
A uniform part includes an original edge with probability \(\lfloor af_e\rfloor/a\), so the bounded local objective converges to (4).
Equality leaves zero deficits at every creation site almost surely by countability.
The signed crossing change at each event then gives precisely its bit.

With no common bound, the open tests for absence or a specified finite component cover the compact space of cuts at each site.
The resulting finite maximum is measurable by finite connected witnesses.
Truncation thus converges locally and keeps the original joint marginal in the limit.
Failure of maximality on any finite component has a finite witness including its boundary and occurrence comparisons.
This proves simultaneity over all cuts without integrating their sizes.

### Triangular selections and actual ranks

On a simple violating arrow path the earliest column is before the final row.
Up to the first later row, the forward shift lies in one cut component and ends at a column free across the cut.
It avoids a loss-one column without reducing size, which is impossible.
Thus the segments are nested along arrows as claimed, and each connected tie lies in one finite cut component.
Reachability and inclusion use countable tests.
Independent marks order the finite tied components equivariantly, and contraction in a forest permits ordering the individual pairs with targets first.

In the converse order at most one block can be split and all crossing edges lie in it.
Its perfect matching saturates the present row subset or remaining column subset, giving exactly the selected bits.
Singleton selections make every selected row first at its own column.
Conversely, choosing a witnessing column by a fixed priority on edge labels has no conflicts and respects triangularity.
The first-neighbor count is a finite sum of cylinder probabilities, so compactness with the graph marginal fixed gives attainment.

At an unmatched row, zero gain in trace rank gives equality of the nested kernels by faithfulness.
At a later cut take a vector annihilated by the other rows in that component and extend it by zeros to all columns present at insertion.
All earlier row equations still hold, so the redundant row still vanishes.
The adjoint in reverse order gives the column assertion.
After one deletion the ranks on each original component sum to the same value as before, and the crossing matching loses no edge.
The vertex cover bound \(l\nu\) forces equality on every resulting piece.
This justifies iteration, with only finitely many deletions needed on a fixed component.

At a common segment, the smaller columns and larger rows each account for distinct crossing pairs outside the middle class.
Removing them costs at most \(l\) per pair and leaves only middle blocks with edges, by the direction of segment inclusion.
The rank left is at least their total row width, so every block is full.
In the lower triangular refinement, removing later rows and earlier columns isolates any diagonal entry up to zero rows and columns, proving fullness there too.
Conversely a full square block admits a perfect matching by the cover bound.
Its row and column restrictions have full rank on the restricted side, forcing equality component by component.

### Logarithms and source scope

The positive path in C2462 (4) has uniformly invertible past compressions on each bounded parameter interval for complex coefficients as well.
The orthogonal normalized columns give an isometry, hence a unitary in the finite stationary algebra, so the differentiated trace identity needs no first row.
Projecting the input onto the chosen block removes every earlier external row from the convolution term.
This projection and omission of the squared norms of those external row vectors can only lower the minimum, giving the asserted direction by trace monotonicity.
Internal minima sum in trace logarithm to the block regularization.
Covariance and equal redistribution over the block preserve the expected sum, bounded per selected row by \(l\log(1+t\|A\|^2)\).
This bound permits rank convergence after division by \(\log t\) as \(t\to\infty\).
At equal ranks, subtraction of the rank term leaves \(\log(s^2+1/t)\) on positive singular values \(s\), decreasing with a uniform upper bound to \(2\log s\).
Both sides allow negative infinity.
For integral blocks the kernel sign hypothesis gives the rank term as a lower bound at fixed \(t\), so selection sizes can tend to the target before taking the logarithmic limit.

The citation to C512 should also identify its [two finite matching facts](../../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) for the fractional and cover bounds.
I checked its attribution to Paffenholz, 19 February 2013, pp. 11–1 and 11–2, at the statement level.
The regular case follows directly since a cover must meet all edges counted with multiplicity and therefore has at least half the vertices.
Only equality of optimal values is needed, with no claim that every optimal solution of the dual program is integral.
I found no unresolved mathematical input in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2465_v1.md#statement) | All matching, count and attainment assertions, triangular and forest converses, actual ranks, logarithms and the sign criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2465_v1.md#argument) | Whole proof from the bounded dual calculation to simultaneous limits, both constructions, rank preservation and analytic comparisons. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite fractional and cover bounds, duality (6), short augmenting paths for named copies and the stationary trace used in C2462. |
| [Finding](#finding) | [C2462](../../claims/Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Cut conventions, intervals and truncation, covariance in kernel coordinates and the proof of (4) for complex blocks. |
| [Finding](#finding) | [C2464](../../claims/Yin_C_A2464_v1.md#decision-reviewed-first-neighbors) | Path shift in (5), ordering ties and compactness of stationary order laws for the first-neighbor objective. |
| [Finding](#finding) | [Paf10, p. 11–1](../../literature/pdf/Paf10.pdf#page=105) | Finite bipartite matching polytope and optimal value at (11.2), as attributed in C512. |
| [Finding](#finding) | [Paf10, p. 11–2](../../literature/pdf/Paf10.pdf#page=106) | Theorem 11.2 on maximum matching and minimum vertex cover, as attributed in C512. |
