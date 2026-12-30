---
author: Yin
---

# Independent review of the singular forest index and its arithmetic application

## Finding

At 2026-12-30T01:26 UTC I found the full statement and argument of [C2504 v1 through its initial decision](../../claims/Yin_C_A2504_v1.md#decision-initial) valid, including the restricted maximum and the uniform bound on principal submatrices.
The reviewed Git blob was `9972efbe38863af5bf614506392c52f19a525c03`.
I was an isolated agent outside proof development and received the proposal and scoped inputs without proposer discussion, defenses or prior findings on this proposal.
I checked the four proved inputs at the uses below, taking their established results as given beyond those interfaces.

The forest gauge with trivial root words leaves the chord words free since killing the forest letters recovers each original chord generator.
Their regular trace in the second tensor factor therefore realizes the greatest rank by C1128 (1), with ordinary division ring rank on \(D\) by elimination.
With no chords the gauge gives the original matrix.
Extending the induced forest on \(Z\) to a spanning forest makes the component kernel columns valid on all rows in \(Z\).
One invertible entry per disjoint column gives a left inverse, and the exterior image costs at most \(|\partial_1 Z|\) dimensions.

For \(e:v\to w\) the reconstruction is \(z_e=(u_e^{-1}x_v,x_w)^{\mathsf T}\), so the two neighbor entries are \(u_e x_w\) and \(u_e^{-1}x_v\).
This matches the initial incidence in C983 (3) and identifies the kernels over the affiliated ring.
On the left regular module the equations \(Bx+Cy=0\) are right \(D\)-linear.
Projecting away the witnesses subtracts the nullity of \(C\) from that of \([B\ C]\), giving exactly the formula dimension.
Basis matrices realize all right subspaces and the integral objective attains its maximum.

The equality rows cost \(\sum_{e\ni v}d_{ve}-s_v\) dimensions since the common coordinate runs over the intersection of the coordinate images.
In (6) the contribution \(s_v-k_v\) is at most one, and an edge subtracts one exactly for a line projecting onto \(D\) in both coordinates.
A component of the coupled subgraph with \(n\) vertices has at least \(n-1\) coupled edges, so positivity forces a tree with every local contribution one.
Any further edge within the union of positive components would allow an independent neighbor variable at an end with nonzero coefficient, contradicting \(k_v=0\).
The line slopes act on the left and are invertible, so propagation from one root gives nonzero values throughout each tree.
Product spaces permit zero exterior values, yielding the asserted principal kernels.

On a bidirectional edge \(e\) from this union to \(w\) outside, the same free-variable test forces \(d_{we}=0\) and \(k_w=1\).
Thus each distinct such \(w\) contributes \(-1\), and a component containing \(h\ge1\) of them contributes at most \(1-2h\le-h\).
This gives the restricted upper bound and equality when the two boundaries coincide throughout.
Both optimizations add over disjoint graphs, with the empty trial giving zero and an isolated zero diagonal giving one.

For the coefficient row \(H=(X,A_1,\ldots,A_s)\), the polar decomposition bounds \((1+HH^*)^{-1}H\) in norm by \(1/2\).
The left multiplier is a unit of \(D\), preserving kernels and the zero pattern.
C2493 (5) with denominator one and \(0<\delta<1/d\) gives rank greater than \(h-1\) on every square shape \(h\le d\), independently of entry heights.
Integrality forces full rank, so each singular component uses at least \(d+1\) vertices, also in every principal restriction.
In the group case C399 v4 (8) at the identity gives integral traces for both supports of each nonzero element of the regular closure.
Faithfulness makes both supports one, so the relative inverse is a two-sided inverse.

For attribution I checked [BGVM20, pp. 8–9](../../literature/pdf/BGVM20--arxiv-v2.pdf#page=8).
Theorems 3.1 and 3.3 support the scalar Hermitian comparison, with the vertex count converting the normalized mass to the index.
The proof uses no result from that comparison.
This finding concerns the freely labelled nullity and gives no determinant bound or completion decision for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2504_v1.md#statement) | Both boundaries, the restricted maximum, equality cases, uniform arithmetic estimate and group specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2504_v1.md#argument) | Whole proof from the gauge and incidence presentation through the coupled components, exterior losses and exclusion of small trees. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension group calculation (8) for projections in the actual regular closure of the complex group ring. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Incidence formula (3) with identity maps on a division ring, its orientation, trial dimensions and attainment. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Tensor rank (1) on the free group of chords with affiliated coefficients and product trace. |
| [Finding](#finding) | [C2493](../../claims/Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Estimate (5) at denominator one on finitely many square shapes after bounding the coefficients. |
