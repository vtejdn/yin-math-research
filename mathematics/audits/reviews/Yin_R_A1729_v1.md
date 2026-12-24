---
author: Yin
---

# Independent review of reduction to bounded signed matrices and restoration at prescribed size

## Finding

At 2026-12-24T20:36 UTC I found both directions of [C1769 v1](../../claims/Yin_C_A1769_v1.md#decision-initial) valid, including the constants and the case \(\mathcal P(C)=-\infty\).
I reviewed the whole proposed argument as a separate agent with no role in its development.
I received the proposal through its initial decision and the mathematical inputs at their cited scopes, including [C1768 v1 through its initial decision](../../claims/Yin_C_A1768_v1.md#decision-initial).
I saw no development discussion, author defense or previous review of the proposal.

### Geometry and size bounds

I checked the estimates used from C1768 directly.
The lift of a locally injective tree map gives a matching over each individual image edge, including parallel occurrences.
Thus Cauchy–Schwarz on the fibers compares the nonnegative test with its image at unchanged squared norm.
The four rays with ratio \(1/\sqrt3\) give \(4/\sqrt3\), excluding degree four or higher after deletion.
For \(s=1/\sqrt2\) the two ends of the segment have combined excess \(2s^{l+1}/(1+s^l)\) against the test vector of squared norm at most twelve.
The resulting excess exceeds \(s^l/20\), even on a return since the test has distinct ends.
For the full norm the neighboring weight at any branch is at most \(s+s^{l+1}\), giving the stated upper estimate by the weighted edge inequality.

The \(3b\) incidences pair into \(3b/2\) chains of total length at most \(d+b/2\).
Hence \(s^l/20\ge 2^{-d/(3b)}2^{-1/6}/20>2^{-d/(3b)}/24\).
At \(d=2N\) the two lower bounds give \(l\ge2\alpha N-2\log_2 20\) and \(\alpha\le2/(3b)+(\log_2 24)/N\).
For fixed \(\alpha>0\) the least integer strictly above \(2/(3\alpha)\) already gives a fixed positive gap in the latter inequality's limiting bound.

### Deletion and compression

The unit pivot removes exactly one rank and its left shear has determinant one.
On the old adjoint kernel the inverse adjoint retains each vector and appends a bounded coordinate, so its squared metric lies between the identity and a finite scalar multiple of it.
Zero padding contributes identity metrics on the extra kernels.
This proves the finite nonnegative cost for either color of leaf.
On a cycle the single remaining label after tree translations generates a cyclic group, including for a double edge.
The finite regular matrix and the Laurent symbol therefore have the trace normalizations used in C1762.
For positive rank the sum of squared moduli of minors of order equal to the generic rank gives a finite nonnegative logarithm by C1762's integral polynomial estimate.
Rank zero contributes zero logarithm.
In a torsion-free group the finite cyclic subgroup is trivial and the infinite cyclic symbol has integral generic rank with trace factor one.
This also covers the case of no branches, allowing the empty remainder.

For length \(L\) even the smaller parameter is \(\lfloor(L-2)/4\rfloor\), and for odd length the parameter is \((L-1)/2\).
Both give the required lower bound \(a\).
The column-to-row product follows from successively trivializing the labels by interior translations, which leave both retained endpoints fixed.
The sign \((-1)^{r_i}\) then gives C1763's positive path convention.
For \(r_i=0\) the term stays in the old row and column block and enters the Schur complement unchanged, with zero contribution to both diagonal metric increments.
Even a return has two separate incidences after splitting.
There are at most \(3b/2\) retained interior vertices and \(3b\) occurrences.
Every retained vertex contributes at least \(2a\) to its diagonal increment, and compression preserves this lower bound on both kernel corners.
The costs are finite, so the additive formula also preserves negative divergence.
All path pivots have integral rank.
Square injectivity makes both kernels zero by equality of the two support traces, ruling out isolated vertices throughout deletion and persisting under removal of square cycle blocks and path pivots.

### Restoration

The size bounds give \(R=N+O_b(1)\), and a sign change at a branch toggles the parity of the number of negative occurrences even with cancellation.
It preserves the singular measures of the matrix and its adjoint.
The remaining \((R-\sum_i r_i)/2\) units give \(N/(3b)+O_b(1)\) units per chain.
Each adds four edges, and splitting between at most two terms makes all parameters positive for sufficiently large \(N\) uniformly in the labels.
Disjoint interiors now ensure simple edges with positive labels.
The shortest length gives \(3s^{l+1}=O_b(2^{-2N/(3b)})\) before padding.
The rank increases by \(R\), and \(r_i\le N\) bounds both squared metrics by \(1+3N\).
Padding preserves these conclusions.
For a square injective input there is no padding and both costs vanish.

### Source scope

The cited project arguments supply the required interfaces.
I found no missing direct source for this proof.
I checked the uses listed below without reauditing the underlying external literature, the mean-length extremum in C1768 or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1769 statement](../../claims/Yin_C_A1769_v1.md#statement) | Both directions, all group and size hypotheses, (1)–(4), zero branches and injectivity. |
| [Finding](#finding) | [C1769 argument](../../claims/Yin_C_A1769_v1.md#argument) | Whole proof including deletion, cycle blocks, signed compression and restoration. |
| [Finding](#finding) | [C1768 statement](../../claims/Yin_C_A1768_v1.md#statement) | Occurrence graph, degree exclusion, chain count and (1), (2), (4). |
| [Finding](#finding) | [C1768 argument](../../claims/Yin_C_A1768_v1.md#argument) | Lift, tree tests, length count and weighted full norm upper bound. |
| [Finding](#finding) | [C1763 elimination](../../claims/Yin_C_A1763_v1.md#elimination-and-mass) | Sign convention, invertible pivots, both kernels and formula (3) including the direct-edge extension. |
| [Finding](#finding) | [C1763 weights](../../claims/Yin_C_A1763_v1.md#norm) | Weighted edge inequality used for C1768 (2). |
| [Finding](#finding) | [C347 v7 metric formula](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Unit shear, complementary kernel correction and zero padding. |
| [Finding](#finding) | [C1762 representations](../../claims/Yin_C_A1762_v1.md#finite-and-cyclic-representations) | Finite and cyclic trace factors for cycle blocks. |
| [Finding](#finding) | [C1762 symbol calculation](../../claims/Yin_C_A1762_v1.md#logarithm-of-a-symbol) | Integral minors, logarithm and generic rank. |
| [Finding](#finding) | [C1765 parity](../../claims/Yin_C_A1765_v1.md#prescribing-the-final-size) | Flipping three occurrences at a branch to realize a prescribed parity. |
