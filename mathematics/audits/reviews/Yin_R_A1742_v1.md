---
author: Yin
---

# Stability of the two endpoint determinants at the critical norm

## Finding

On 2026-12-24T22:04 UTC I independently checked the full statement and argument of [C1780 v1 through its initial decision](../../claims/Yin_C_A1780_v1.md#decision-initial) and found them valid.
I worked as an isolated reviewing agent outside proof development, with the fixed proposal, its mathematical prerequisites and the applicable rules.
I inspected the invoked arguments of C1778 and C1779 directly, without proposer discussion, defenses or prior findings on this proposal.
This finding covers the stated case in which no two single contacts on the chosen geodesic are two levels apart.
The proof gives existence of an absolute constant, with no numerical value or claim about optimality.

### The borderline contacts

Failure for every positive constant would give counterexamples with \(\epsilon=2^{-n/2}/j\) for successive integers \(j\), even if their sizes stayed bounded.
The intermediate distance layers give \(2m\le n\), so both \(2^m\epsilon=o(1)\) and \(\sqrt\epsilon=o(s^m)\) hold.
The line inverse at \(\lambda\) has norm at most \(1/(\lambda-2)\) before scaling.
The uniformly bounded extension therefore gives (3), and the pairing \(2s^{|i-j|}\) leaves only the span-two equality to check among the excluded configurations.

For \(A_i,B_{i+1}\) the proposed vector \(z\) has squared norm \(12\).
Its three unit entries have no other neighbors in the support besides \(P_i\), and the sum at \(P_i\) is \(9/2\).
Thus the squared norm of \(Az\) off the support is at most \(12(2\lambda+\epsilon)\epsilon\).
Eventually \(\|A\|^2<5\), so the four neighbors already present exhaust the degree at \(P_i\).
At an extra neighbor of the earlier segment the two possible line terms, when both present, differ in magnitude by a factor of two.
Their sum up to sign, or a single term, has distance at least \(c s^m\) from the integers by the odd numerator or irrationality argument.
This contradicts the preceding bound, forcing \(i=0\) by the degree of \(u\) in \(K\).
The remaining finite row products with the row of \(u\) are integers tending uniformly to zero.
This row gives a nonzero kernel vector in the state deleting \(u\), since even when the column of \(v\) is deleted its entry was zero.
Reversal preserves nonvanishing of both determinants.

### Paths and levels

The distance layers between the line and a vertex at distance \(k\) from the contacts give \(\epsilon 2^k=o(1)\).
The induction excludes extra edges back to the path, and bipartiteness separates the two proposed successors.
Their test has value \(-1/3\) with squared norm at most \(2^{k+1}+4/9\).
Consequently every component beyond the contacts is a path, with contact incidences confined to its ends.

With \(t=s^l\), the two endpoint diagonals after interpolation are \(t^2/(1-t^2)\) and the off-diagonal changes by \(\pm t/(1-t^2)\).
The geometric tails have uniformly bounded squared sums, giving (4) with error \(o(t)\) since \(l\le n\).
Zero is excluded, and for an additional direct edge the upper bound is at most \(s^3/(1-s^3)+o(1)<s\).
For the remaining spans \(L\ge3\), the positive gap in the proposal excludes \(L\le l\), leaving \(L=l+2\) by parity and distance.
For three contacts meeting the same component the sum of consecutive spans minus the outer span would be at least four, contradicting the bound two.
Hence every third contact has unchanged entries to the ends, including a contact at an end center.
Now \(\epsilon=o(s^{2l})\), so their squared moduli are at most \((4/3+o(1))s^{2l}<s^{2l-2}\).
This restores the exclusions used in the level count of C1778.
In particular a consecutive single pair adds one vertex at the linked center if linked on one side, and with no link forces the adjacent negative square by the cut vertex condition.

### Layers and determinants

With two vertices per intermediate layer, even \(m\) gives equal side sizes before deleting one terminal, contradicting squareness.
For odd \(m\ge3\) the ray and initial pivot changes are positive semidefinite of order \(O(\epsilon)\).
Along normalized permutations the inverse difference is bounded by the pivot difference since both inverses have norm at most one.
If \(C_1\) is mixed, its bounded multiplier still gives initial error \(O(\epsilon)\).
Each permutation step at most doubles the preceding error and adds \(O(\epsilon)\), giving total error \(O(2^m\epsilon)=o(1)\) up to the test for a later mixed step or the terminal.
Two parallel double rows at the first step violate invertibility of \(C_1\), and later the test \(3-8/h\le-3/7\) excludes them.

At \(D(7/3)\) the two rejected pairs of distinct eligible rows give determinants \(-11/9\) and \(-5/9\) in the next pivot.
The surviving pair gives \(E\), where the least terminal value is \(8/7\) and the remaining row pair gives determinant \(-21/49\).
Repeated eligible rows fail strictly at both matrices.
Order reversal under inversion and continuity at these positive matrices preserve the exclusions under the diagonal perturbations.
The terminal direction \(a\) also fails strictly, leaving \(\pm b\).
The only possible mixed factors are at the first and last odd positions.
They are unimodular, and the scalar products in C1779 give zero or absolute value three, leaving \((3,1)\) by nonvanishing.

I also checked the block examples in C1779.
The adjacent negative square gives \((2,1)\) and a positive final two-dimensional form with determinant \(1/3\).
For \(m=3\) and \(C_1=K_0\), the path through the first input and second output leaves two double contacts, and \(w=b\) gives terminal value \(6/7\) and determinants \((3,1)\).
The cited project arguments and direct calculations supply all substantive inputs in this scope.
I found no missing source dependency and did not assess the constructions with cuts or completion of any broader objective.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1780_v1.md#statement) | All graph, determinant, geodesic and norm hypotheses, absolute constant, shape and exact endpoint values. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1780_v1.md#argument) | Whole proof including both orientations of the mixed contact pair, uniform path estimates, counting and perturbed pivot tests. |
| [Finding](#finding) | [C1778](../../claims/Yin_C_A1778_v1.md#decision-reviewed-two-layers) | Line and path elimination, span exclusions, link intersections and level count with the recovered bounds. |
| [Finding](#finding) | [C1779](../../claims/Yin_C_A1779_v1.md#decision-reviewed-two-primes) | Endpoint states, block determinant formula, successive pivots, continuation inequalities, terminal signs and both block examples. |
