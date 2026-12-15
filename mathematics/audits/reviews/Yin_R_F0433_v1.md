---
author: Yin
---

# Reconstruction on a sparse graph and simultaneous wedge tests

## Finding

At 2026-12-15T19:39 UTC I completed an independent check of the [candidate dated 2026-12-15T19:37](../../claims/Yin_C_F0429_v1.md#decision-graph-candidate) in a separate Codex context outside proof development.
I formed my findings from the statement, argument, polynomial sign estimate, Task contract and applicable rules before consulting the cited proposal and the earlier review of the sign estimate.
I received no development discussion or proposer defense.

Both reconstruction and the joint count hold under the stated deterministic hypotheses.
The list need only contain a suitable record for each admissible input.
There is no requirement to realize every assignment of decisions in the gap in (3).
The existence of suitable graphs and relations in a random model and the completion of [F0012](../../tasks/Yin_T_F0012_v4.md#contract) remain outside this finding.

### Accuracy and coverage

For recovery of the source of a strong arrow, the determinant differs from \(r_{ij}(t_j\wedge t_i)\) by \(O(n^{2A}(\eta+\xi))\).
The two residuals at \(t_i\) are bounded by
\[
 |w\wedge(t_i-p_{ji})|\le \|w\|\xi+|r_{ji}|\eta\|t_j\|,
 \qquad |(w-p_{ij})\wedge t_i|\le(\eta+\xi)\|t_i\|.
\]
The inverse thus costs only one factor \(e^\sigma\) beyond polynomial losses, even at the strong cutoff.
For two incoming arrows the determinant perturbation is \(O(n^A\eta)\).
The part of each residual due to direction error contains its own multiplier, so two weak arrows give the claimed gain even if either multiplier vanishes.
One sufficiently large exponent in \(P\) covers these bounds and the determinant margins.

In the common extension the deficient set may intersect \(J\).
Property 1 still gives average degree into \(J\) at least \(D/4000\) if the deficient set has size at least \(\lambda n\), contradicting the cutoff.
With many weak arrows, deleting up to \(\lambda n\) sources leaves at least \(0.009996Dn\) weak arrows, exceeding the \(0.00401Dn\) upper bound if too few targets qualify.
The pair hypothesis applies to the qualifying incoming sources themselves.
Each iteration therefore starts with sufficient coverage regardless of which vertices were lost.
The first offset and extension cost at most \(2P^2(e^{-\sigma}+\xi)\).
The later recurrence gives the displayed inductive bound in the candidate, with all intermediate errors below \(P^{-1}\) since \(H\log P=o(\sigma)\).
Its final value is at most \(e^{-2\alpha n+o(n)}\).

With few weak arrows, after peeling there are at least \(0.08Dn\) edges and hence at least \(0.04n\) vertices.
For \(0<|S|\le(\log n)^4\), a closed neighborhood of size at most \(2|S|\) would contain at least \(D|S|/100\) edges against the upper bound \(2D|S|/1000\).
Since \(2^H>(\log n)^4\), every ball reaches the required size.
The expected root count is at most half the budget, so the probability of exceeding it is at most \(1/2\), while the probability of missing any ball is \(o(1)\).
Both orientations are strong along the resulting paths, permitting recovery from smaller distance to larger.
The maximum propagated error is bounded by \((2Pe^\sigma)^H\xi=e^{-6\alpha n+o(n)}\), sufficient at every step and after extension.

### Counting and measurability

The \(O_D(n)\) edge, neighbor-pair and root bits determine every layer by fixed orders.
A constant factor in degree at each of \(2H+2\) layers gives a fixed power of \(\log n\).
The subgraph and system choices are repeated per sample, but the union of used ordered edges has size at most \(4Dn\), each with at most \(n^A\) common labels.
Including the threshold, the real dimension is at most
\[
 1+A\log n\left(4n/(\log n)^2+2\sqrt n\right)=O_A(n/\log n).
\]
The error in each wedge is \(O(n^Ae^{-\alpha n})\), so every tie-free threshold in the prescribed interval works simultaneously in both implications.
For a computed wedge \(N/Q\) the comparison uses \(|N|^2-u^2|Q|^2\) at threshold \(u\), with positive squared moduli required for all intermediate denominators.
The sum of the degrees is polynomial in \(n\).
The sign estimate therefore gives \(\exp(O_A(n))\) patterns for each fixed discrete choice, including when some comparisons are constant.
An identically zero required polynomial rules out the choice.

The strict tests and open threshold interval persist on a neighborhood in the real variables.
Rational representatives need only preserve the pattern, so no density on the original constrained data is required.
For Borel coefficients the first occurrence of a given distinct pattern at any specified enumeration index is a finite Borel test.
Absence is a countable intersection, which also permits Borel padding.

### Sources

I checked the direct proof of [the sign estimate](../../claims/Yin_C_F0409_v2.md#signs).
Distinct patterns yield distinct interior maxima because the unperturbed polynomial vanishes on every region boundary and the perturbation is uniformly small.
The gradient equations reduce each pure power of degree \(d\) to lower total degree, so interpolation at the chosen maxima bounds their number by \(d^a\).
For the attribution to Milnor I used the [earlier source check](Yin_R_F0413_v2.md#finding) at its recorded scope.
The [two-orientation proposal](../../ledger/Yin_L_F0080_v7.md#recovery) identifies the origin of the tree and intersection arguments.
All required graph and precision estimates are established in the candidate itself.
I found no unresolved source input for these conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0429_v1.md#statement) | Graph and transversality hypotheses, directed data, selected and omitted sets, precision, system count and degrees. |
| [Finding](#finding) | [Joint count](../../claims/Yin_C_F0429_v1.md#samples) | Sample quantifiers, common labels, candidate bounds, list size, both implications and Borel enumeration. |
| [Finding](#finding) | [Line formulas](../../claims/Yin_C_F0429_v1.md#formulas) | Full reconstruction proof beginning with the two inversions, error margins, initialization and common extension. |
| [Finding](#finding) | [Many weak arrows](../../claims/Yin_C_F0429_v1.md#many) | Incoming counts, changing omitted sets, contraction and accumulated errors. |
| [Finding](#finding) | [Few weak arrows](../../claims/Yin_C_F0429_v1.md#few) | Peeling, ball growth, root budget and strong propagation. |
| [Finding](#finding) | [Choices and signs](../../claims/Yin_C_F0429_v1.md#count) | Discrete encoding, degree, dimension, threshold slack, strict tests and measurability. |
| [Finding](#finding) | [Polynomial sign bound](../../claims/Yin_C_F0409_v2.md#signs) | Direct proof of (2) and application to all required real tests. |
| [Finding](#finding) | [Source check](Yin_R_F0413_v2.md#finding) | Prior inspection of the attribution of the sign bound to Milnor. |
| [Finding](#finding) | [Proposal](../../ledger/Yin_L_F0080_v7.md#recovery) | Origin of the two reconstruction mechanisms only. |
