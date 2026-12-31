---
author: Yin
---

# Independent review of the stationary coordinate and both modular ranks

## Finding

At 2026-12-31T21:24 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2820_v1.md#statement) and [argument](../../claims/Yin_C_A2820_v1.md#argument) of C2820 v1.
The reviewer had no part in development and received the fixed mathematics and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior findings or development discussion.
The argument establishes the stated simultaneous bounds in both weight regimes and preserves the asserted construction costs.

### Incidence graphs and cost

In the [partitions](../../claims/Yin_C_A1108_v1.md#partitions-and-their-incidence-graphs), the stationary coordinate is one common integer along the entire cycle, including any diagonal line.
For \(j=2,3\) the cyclically adjacent colors exhaust the pairs of colors, so all are distinct.
With \(e\in\{0,1\}\) diagonal lines, a fixed color list allows \(O(P^{1+dj-e(d-1)})\) point lists.
In both the original and the [longer time range](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division), distinct points on a line have distinct times modulo its prime.
Each off-diagonal color therefore prescribes all \(d-1\) random entries.
The three-prime estimate within one ordered pair and independence between pairs give probability \(O(P^{-(d-1)(j-e)})\).
The product is \(O(P^{1+j})\) in both cases.
Counting the two sides, endpoints and color lists gives \(O(P^{7+4\cdot10^{-6}})\) cycles in expectation.
Finite search and at most three deletions per short cycle suffice, leaving \(O(SP^9)\) correction positions.

In the [routing](../../claims/Yin_C_A1108_v1.md#moving-rows-to-line-coordinates), both the first shift and the required first wrap bit vanish for every active point.
Omitting that coordinate's translations preserves the inverse path calculation on the whole lattice, including unused states.
The other bit tests still select whole tables or bit classes, and the translated kernels agree modulo each prime in the class.
Along a line the first spatial factor is constant in time, so the degree bound and both ranges of the [integral division](../../claims/Yin_C_A1108_v1.md#dividing-the-aligned-sum) survive.
The grid, diagonal twist and prime masks are unchanged.
Thus the scalar estimates still use \(d\) spatial coordinates and the original bit bounds.
Each step contributes separately, with no accumulation of clearing factors along a path.

### Auxiliary faces

In the [position assignment](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), the role, time, state and source coordinate in (19) recover the point for the given cell by path inversion.
In (20) the intercept is already specified.
The common sheet index recovers both physical sheets once the cell is fixed.
At each role and time a line with sheet has at most one assignment, and changing the role or time changes \(w\).
Thus the partial matchings and the bound on \(W\) persist, giving the same cost (22) by [C1110 (1)–(4)](../../claims/Yin_C_A1110_v1.md#statement).
The [batch and determinant estimates](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) and the [equal-weight conclusions](../../claims/Yin_C_A2801_v1.md#costs-and-the-final-columns) use no further variation of the directions.

Every use of an auxiliary label fixes its position, hence the same \(u,v,y_1\) across cells and copies.
The value of \(y_1\) there equals the line's first coordinate even at an intermediate step.
Consequently \(\chi(\lambda)-\chi(\mu)=(v-u)\tau(y_1)=\chi(\xi)\) simultaneously on all auxiliary faces.
The same subtraction checks the [point triangles](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation), with zero difference on the diagonal since \(\chi(\zeta)=0\).
Centrality is automatic in the additive target.

### Rank comparison

In the [main factors](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), ordinary transposition over the field puts \(J'_g\) on the input side of \(V_g^{\mathsf T}\) and leaves \(b\) uninverted.
Both stacks send sheet \(j\) to \(j+p\rho\).
Undoing these shifts gives disjoint sheet summands with exponents \(-\rho\tau\) for \(U_g\) and \(+\rho\tau\) for \(V_g^{\mathsf T}\).
The chosen columns are active, \((Q_g/p)w_p\) is a unit by [C1108 (3)](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights), and the time weights on \([s]\) are units since they are one or signed binomials of order below \(p\).

The \(s\) translates of \(f\) have identity evaluation matrix on \([s]\).
Any \(2s-1\) distinct residues detect every nonzero linear combination by the degree bound \(2s-2\).
Together with the other \(s^d\) coordinate rows this yields the full grid span in each interval.
Uniformly for \(P<p<16P\), the interval count \(m=\lfloor p/(2s-1)\rfloor\) tends to infinity and is eventually at most \(R\).
The first \(m\) block rows give a nonsingular Vandermonde matrix on \(x^{\pm i}\), \(0\le i<m\), for each fixed sign.
Summing the \(S\) sheets proves (1), and appending corrections cannot lower either rank.
Evaluation of the Laurent entries at one recovers the [augmented main ranks](../../claims/Yin_C_A2815_v1.md#at-a-single-table) bounded by \(S s^{d+1}\).

The four cited constructions were supplied as inputs.
Their uses here were checked without reauditing their upstream proofs or sources.
No further external premise was needed for the new steps.
The finding concerns the factors before the common multiplier and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2820_v1.md#statement) | All assertions for the original and equal grid weights, including simultaneity and the comparison at augmentation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2820_v1.md#argument) | Entire proof, including cycle counts, cost and routing, auxiliary labels, both sheet maps and interval ranks. |
