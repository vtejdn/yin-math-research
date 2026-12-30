---
author: Yin
---
# Independent review of the opposite products in C2577

## Finding

At 2026-12-30T17:03 UTC an isolated agent outside proof development checked the whole statement and argument of C2577 v1, including the cost conclusions.
The initial inputs were the fixed mathematics, the indicated dependency texts, the A0006 v2 contract and the applicable rules and instructions.
The reviewer received no development discussion, author defense or prior finding.
I find the argument valid at the stated widths, supports and changes of basis, with the signed binary addition model of C2488.

For (2), a coefficient of absolute value one makes the horizontal matrix surjective and the vertical matrix injective over \(\mathbb F_p\) for each prime \(p\mid d\).
Thus an order \(n\) minor of any lift survives over \(\mathbb C\), even with repeated group labels.
Both rectangular determinant estimates in (4) use contractions after normalization, and the sum incurs exactly the indicated row overhead from \([I,I]\).
Since \(b\le n\) and \(\|C_a\|\le l\), the error in the upper bound in (5) can be taken to be
\[
               n\big(2l\log(1+l^2)+l\log 3\big).
\]
Every entry of \(L_a\) is divisible by the full \(d\), so the maximal minor bound uses no primality assumption.
Compressing by \(P,Q\) with \(PBQ=I_n\) makes the coefficient errors exactly \(PL_aQ\).
The product through width \(b\) has regular rank at most \(b\), so the sum of the uncompressed error ranks is at least \(\delta n\).
Summing (5) over at most \(l^2+l\) labels gives (2) with \(c=\delta/(3(l^2+l))\) for sufficiently large \(d\) depending only on \(l,\delta\).

For (7), in marked evaluation coordinates the inverse line factor selects all marked summands on its line.
The pairing inverses cancel on those summands and the two evaluation changes cancel in the order of the respective normalizations.
The marked sum is therefore \(-I\), independently of the point factorizations.
The sum over all points vanishes line by line, giving \(I\) on the complement.
Restriction of scalars preserves the identities, and conjugation preserves the two masks because each mask block is scalar.
Each same-sign block can consequently be lifted by sums of products of opposite-sign lifts.
Zero padding preserves singular values away from zero, and (4) charges only a bounded multiple of the largest such \(\Phi\) plus \(O_l(n)\).
The lower bound concerns this maximum.
For C2487 the map \(J\to H\) retains the coefficient lists and gives \(1-\zeta\) of regular rank one for (2), without comparing ranks on different groups.

For (8), passage to the full complex compares paths with common endpoint tree corrections.
The link bounds permit the Euclidean metric of C787 in both cases.
The leg weights in C2484 rule out a closed lift for unequal points.
At fixed color, uniqueness of the lifted geodesic between the tips separates line edges.
For different colors and \(k\) incidences the hexagon angles total at least \((5-k/2)\pi\), forcing \(k\ge2\).
Incidences confined to one path would give a shortened pentagon with angle sum at least \(7\pi/2\).
Shortening both paths to tips of the same type would give a quadrilateral with angle sum greater than \(2\pi\).
These bounds use triangle comparison along a fan of diagonals and allow a nonsimple boundary.
With different tip types the two mixed faces have the same lifted line edge by geodesic uniqueness.
The mixed relation then identifies the two leg products, while the diagonal relations contribute respectively \(\zeta^{b_z}\) and \(\zeta^{b_w}\), which differ.
Separation in \(H\) also separates the labels in \(J\).

The weight \(e_z-e_w\) distinguishes the ordered pair and excludes \(1,\zeta\) in C2484 even for arbitrary intermediate conjugation.
In C2487 the point blocks isolate the ordered pair under block diagonal conjugation, and the identity term vanishes in those off-diagonal positions.
This only requires separation within a fixed pair.
It gives the opposite product on both groups and the complementary numerator on \(H\).
The coefficient estimate follows from inverse order by tracing against the positive Gram matrix, then integrating and compressing to a scalar submatrix.
It uses just the support bound, so additional labels in an overgroup are allowed within that bound.

In the gate estimate the retained input wires give the initial identity Gram matrix, and each added row costs at most \(\log 5\), with at most \(b\log 2\) more for outputs.
For the modular coefficient lists the free scalar operations are signs, copying and zero.
Lifting these operations and signed sums gate by gate and assembling the fixed supports adds only \(O(b)\) signed sums.
Thus (3) yields the claimed order \(mn\), including order \(m^6\) in C2484.
This check does not extend to free arbitrary residue multipliers, unrestricted extra modular labels or the divided residual.
I checked the cited dependencies at their uses and the contract for scope only.
This finding gives no determinant-class conclusion or Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2577 statement](../../claims/Yin_C_A2577_v1.md#statement) | Both bounds, quantifiers, allowed changes of basis, overgroups and signed addition conclusions. |
| [Finding](#finding) | [C2577 argument](../../claims/Yin_C_A2577_v1.md#argument) | Whole proof from (4) through the circuit deductions, including both constructions and the separation argument. |
| [Finding](#finding) | [C2484 statement](../../claims/Yin_C_A2484_v1.md#statement) | Widths, fixed supports, central order and modular product. |
| [Finding](#finding) | [C2484 argument](../../claims/Yin_C_A2484_v1.md#argument) | Edge presentation, link bounds, line sums, marked pairing and pointwise factor normalization. |
| [Finding](#finding) | [C2487 statement](../../claims/Yin_C_A2487_v1.md#statement) | Actual widths, quotient map, central order and projected target in (1). |
| [Finding](#finding) | [C2487 lines and faces](../../claims/Yin_C_A2487_v1.md#lines-and-faces) | Based paths, full mixed faces and central corrections. |
| [Finding](#finding) | [C2487 link projections](../../claims/Yin_C_A2487_v1.md#two-trees-and-a-length-bound) | Combinatorial girth for the Euclidean metric. |
| [Finding](#finding) | [C2487 fixed supports](../../claims/Yin_C_A2487_v1.md#the-fixed-supports-at-every-precision) | Line cancellation, (7), point supports and both outer normalizations. |
| [Finding](#finding) | [C787 triangle complex](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Euclidean cover, tree paths and central generator. |
| [Finding](#finding) | [C2488 height estimates](../../claims/Yin_C_A2488_v1.md#the-two-upper-bounds-on-height) | Trivial subgroup compression and the integrated Gram inequality. |
| [Finding](#finding) | [C2488 gate estimate](../../claims/Yin_C_A2488_v1.md#size-of-the-two-factors) | Equation (9), unitary operations and integer lifts of signed coefficient circuits. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the determinant questions only. |
