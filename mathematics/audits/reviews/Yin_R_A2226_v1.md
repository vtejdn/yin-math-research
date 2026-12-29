---
author: Yin
---

# Independent review of cyclic differences and scaling with malnormal denominators

## Finding

At 2026-12-29T05:42 UTC I found the full argument of [C2259 v1](../../claims/Yin_C_A2259_v1.md#statement) valid for (1)–(3) as stated.
I reviewed the proposal through its initial decision of 2026-12-29T05:40 UTC, Git blob `35e4691814f210be35b5c0115a61110ea468f6ee`.
I was an isolated agent outside proof development.
I read the proposal and then the four declared inputs at the scopes below, without proposer discussion, defenses or prior review findings.

With left generator edges, finite boundary tests exactly the left translates in Stallings's algebra.
Right translations preserve the graph, and when there are finitely many ends the kernel of the action on them has finite index and coarsely dense orbits.
Moving the separator into one infinite component leaves all the other ends connected, excluding a finite number greater than two.
In the two-ended case the nested translates have disjoint separators, so a finite path rules out both a missing vertex in the exhaustion and a vertex in the forward intersection.
The finite strip gives finite index, and summing shifts along the central cyclic core proves cyclicity under torsion-freeness.
Stallings's infinite-ends alternative contradicts amenability, leaving one end.

In (4) the first difference reads exactly the transported coordinate at \(lD\).
An eventual constant is fixed by the second affine action since there are infinitely many cosets, so the proposed \(w\) is independent of representatives and has the required sign.
The trivial stabilizer case follows by cutting out the finitely many exceptional edges.
For infinite \(D\), finitely many orbits of exiting edges control the union of all small components.
In each large component the translated shortest paths with a common first edge lie beyond that edge in a single component.
Undoing one translation gives a ray in the original component escaping every invariant subgraph with finite quotient, since each such subgraph lies at bounded distance from \(B\).
Two such components thus distinguish coherent choices already at \(B\) in the full graph.
Inversion converts the right translations to the left action, and malnormality gives precisely the commensurator required by Bowditch.

The surface alternative leaves only a virtually abelian group by amenability and infinitude.
For a splitting, the fixed subtree argument forces a translation, and disjoint endpoint pairs give free generators by taking powers.
An invariant triple would fix its center.
On an invariant line the edge stabilizer equals the kernel, since inversions are excluded.
At a fixed end the shift kernel is an increasing union of cyclic edge stabilizers.
Both give the required nontrivial normal abelian subgroup without identifying any edge stabilizer with \(D\).

Malnormality and normality make \(A\) act freely on every coset, and a cyclic \(A\) would be centralized by a nontrivial square in \(D\).
Thus each orbit has infinitely many \(r\)-lines.
The orbit coordinates trivialize transport by \(A\), so the formula for \(u\) follows directly from \(c(ba)\).
The finite support of \(c(r)\) bounds all exceptional lines across all orbits.
Comparison with one constant line in each affected orbit suffices, even without uniform support bounds for other elements.
After subtracting the resulting finite coboundary, normality forces each remaining value to be \(A\)-fixed and hence zero.

For (2), a nonzero quotient class forces the phases to respect all relations via the inverse scalar action on its line.
In C2251's projection test the trace lost on the meet is \(O(\delta\epsilon)\).
For largest order \(R\), orthogonality of centered cyclic algebras bounds each term of order \(r_l\) from a different generator by \(O_\delta(\epsilon^{R-r_l+1/2})\) in scaled norm.
This separates the top coefficients on fixed representatives, and descending in order gives uniqueness of the principal parts modulo the group ring.
Monomial changes of representatives preserve all pole bounds.
The two applications of (1) use only finitely many orbits by finite generation, first with the stated intersection stabilizers and then with trivial stabilizers.
One infinite-order generator kills the remaining invariant by affiliated invertibility.
C2251 covers the nonamenable case directly.

For (3), a shared nonidentity element forces equality of the two malnormal cyclic groups by its centralizer.
Otherwise the generated group is noncyclic.
The relation gives \((1-h)PQ=\lambda dP\), and moving the right labels gives finitely many conjugates with the same intersection property.
Reversing a generator preserves the simple fraction span, which lies in C2255's span of two-sided translates.
Its equal-subgroup and product exclusions therefore apply.

I checked applicability of the recorded external theorems and the indicated fixed Claim inputs.
I did not re-audit the original source proofs or the entire earlier Claims.
This review covers no general determinant bound or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2259_v1.md#statement) | All hypotheses and conclusions of (1)–(3), including arbitrary fibers, the left order restriction and the unit assumptions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2259_v1.md#argument) | Full proof from ends and the affine potential through the splitting, finite support, closure and scaling arguments. |
| [Finding](#finding) | [Sta71, Yin U001](../literature/Sta71/Yin_U001.md#ends) | Boolean algebra convention and infinite-ends implication for finitely generated torsion-free groups. |
| [Finding](#finding) | [Bow02, Yin U001](../literature/Bow02/Yin_U001.md#the-alternative) | Section 1 coends and Proposition 14.3 with a two-ended self-commensurating subgroup of codimension one. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Leading coefficient separation for the prescribed phases and orders and nonamenable closure with first differences. |
| [Finding](#finding) | [C2255](../../claims/Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Cases 2 and 3 for equal subgroups or a product in the simple fraction span. |
