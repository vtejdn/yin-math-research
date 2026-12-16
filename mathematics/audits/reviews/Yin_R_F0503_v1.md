---
author: Yin
---

# Short lists of directions for marked pairs

## Finding

At 2026-12-16T01:33 UTC an isolated agent independent of proof development checked the whole [F0499 v1 candidate](../../claims/Yin_C_F0499_v1.md#decision-sampling-candidate) dated 2026-12-16T01:31.
The initial inspection used the statement, proof, indicated mathematical inputs and Task scope without development dialogue, proposer defenses or prior findings on this candidate.
I find the short-list assertion valid, including the adaptive choices, arbitrary probability measure and determinant ties.

### The marking event

For fixed counts write \(h=\sum_i h_i\).
Each ordered pair uses one independent position, and its at most \(2n^C\log n\) labels belong to the prescribed system before marking.
The passing sets increase since both disk inclusion and the two thresholds favor passing as the step increases.
The strong norm threshold dominates \(2\sqrt d\,e^{g/2}\) eventually, and the last step is exactly the weak test.
The annular estimate applies with enlargement exponent \(\gamma/L\), degree at most \(2C_1n\) and loss parameter \(1/(8L)\).
One evaluation gives the required marginal success probability for each label, including a zero residual.
The numerical case needs no draw.

In the polynomial comparison \(Q\) and the squared residual have degree at most four each in the indicated real variables, so \(P\) has degree at most nine.
On passing at \(j\), division by \(Q>0\) bounds the two terms of \(P/Q\) by \(e^{-g/(2L)}\) and \(e^{-g/L}\), respectively.
If the norm fails at \(j+1\), the constant term alone exceeds \(e^{g/(2L)}Q\).
If the residual fails there, the sampled lower bound gives \(w|f(z')|^2>e^{3g/(4L)}\).
The constant term is positive even at \(Q=0\).
These margins suffice for the two separated comparisons.

The number of real variables is \(2d(n+2h)+2d^2n+1\).
With \(k=\lfloor\delta n b_n\rfloor\), the contribution of \(n\) is \(o(k)\) for every fixed \(\delta>0\), and that of \(h\) is at most \(4d\kappa(k+1)\).
Thus the fixed degree cost permits \(\kappa\) depending only on \(d,C,\chi\).
The log cost of the count choices is \(O(n\log\log n)=o(k\log n)\).
The marked-word estimate therefore gives the claimed probability with the strict weak-count conclusion, since \(n^{-\chi}n^2=n^{2-\chi}\).
Values of the directions at the sampled point and the vectors for the norm test are separate variables.
This allows substitution of the latter at any \(z\) and of the leaf inverses after marking, with no union over disks, scales or matrices.
The coefficient lists remain fixed throughout.

### Selecting one set

The standard columns give determinant modulus \(e^{-dt}>0\).
If a filtered new column has coordinate modulus at least two in some maximizing basis, multilinearity gives at least twice the old maximum upon replacing the corresponding basis column.
Among \(N+1\) draws, every draw whose deletion reduces the maximum must occur in any one maximizing selection, so there are at most \(d\) such draws.
Repeated indices cannot cause an extra loss on deletion.
Exchangeability bounds the probability for the last draw by \(d/(N+1)\).
Conditional on the first \(N\) draws, each direction index has probability \(1/h\) when \(h>0\).
Consequently summing the expected number of qualifying indices over leaves bounds the expected weak pair count by \(nhd/(N+1)\), even taking a union over maximizing bases separately for each pair.
When \(h=0\) all pair tests are empty.

The finite union over bases is measurable, so integration and finite averaging give a single sample for the chosen measure.
Dividing the integrated bound by \(n^{2-\chi}\) gives at most \(2d n^{-\chi}\log n\), eventually at most \(n^{-\chi/2}\).
Off this exceptional set the weak bound holds for every simultaneous choice of one basis per leaf.
The marking implication then excludes \(\delta n b_n\) or more strong marked pairs for any such choice.
This also works for a point mass and needs no measurable tie-breaking rule.

### Sources and scope

The fixed word count and regular-chart estimate supply the necessary inputs at their stated scopes.
The new comparison, determinant replacement and finite averaging steps use direct calculations, with no unresolved external source identified.
At each point the matrices are indeed drawn from at most \(N+d\) common columns, and in the ordered grids the packet count can follow the corresponding packet length.
The subsequent common-direction test still requires its own disjoint packets, sampling law and sufficiently many qualifying tests.
This review covers neither a derivation of those hypotheses from the short list alone nor completion of the almost-sure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Short list](../../claims/Yin_C_F0499_v1.md#statement) | All thresholds, quantifiers, fixed menus, probability, measures and ties. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0499_v1.md#test) | Nested tests, marginal evaluation, separation, dimension and union bound. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0499_v1.md#sample) | Determinant growth, deletion, pair counts, integration and final implication. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_F0492_v1.md#statement) | Fixed regular charts, degree and lower sampling estimate (2). |
| [Finding](#finding) | [Common direction](../../claims/Yin_C_F0498_v1.md#statement) | Finite common column list for the possible subsequent use only. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Relative order of packet length and count for the indicated application. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the motivating question only. |
| [Finding](#finding) | [Labeled words](../../claims/Yin_C_F0491_v1.md#statement) | Object and label bounds, witness law, separation and dimension hypothesis. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_F0492_v1.md#test) | Intermediate disk scales and marginal sampling convention. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0491_v1.md#marks) | Distinct positions, fixed systems and exponential probability for one position per object. |
