---
author: Yin
---

# Sparse candidate positions and the count of missed directions

## Finding

At 2026-12-27T15:18 UTC an isolated agent for Yin independently reviewed the full [candidate dated 2026-12-27T15:15](../../claims/Yin_C_F0773_v1.md#decision-sparse-candidates-candidate).
The reviewer took no part in development and received the fixed candidate, its listed inputs and the review scope before forming findings.
No prior reviews, development discussion or author defenses were used.
The dependency checks concern the stated interfaces and their use below.
This review covers neither a prescribed response estimate nor completion of Axis B.

**Verdict.** Keep the candidate open.
The cited polynomial sign estimate does not give the uniform incidence bound used for vectors chosen after seeing the candidate graph.
The sampling and weight calculations stand separately.
The returns and primary packet arguments work conditional on the required incidence property.
This is a gap in the proof of that property and supplies no counterexample to the statement.

### Uniform incidence and source coverage

For fixed pools and minor choices, the tests of membership in the span and of the coefficient moduli do use bounded-degree polynomials.
A common positive perturbation smaller than every nonzero absolute value in a finite test recovers weak signs from pairs of strict signs.
The empty list tests whether the center vector vanishes.
The problem is the number of real parameters, since the center vectors and the lists at the different leaves can all vary.

With \(a=O_d(n)\) variables and \(O_d(t)\) polynomials of bounded degree, [the selected estimate (2)](../../claims/Yin_C_F0409_v2.md#signs) gives
\[
 (2+2\textstyle\sum_i\deg f_i)^a
       \le \exp\!\big(O_d(n\log(2+t))\big).
\]
Its base has no divisor \(a\).
Padding by unused variables cannot introduce that divisor.
For \(t\) of order \(nb\), even the minimum of this estimate and the trivial \(2^t\) count for subsets gives no \(o(nb)\) bound on the logarithm when, for example, \(b=\log\log n\).
The fixed-dimensional test in [the earlier center argument](../../claims/Yin_C_F0755_v1.md#centers) holds the center data fixed and varies a single list.
It does not supply the missing estimate for joint variation.

The remaining double sampling calculation is valid given the asserted growth bound.
The first witness is selectable from finitely many sets and the second sample sees its lower count with probability at least \(1/2\).
Before degree truncation, eligible indicators are independent at distinct unordered pairs, with identical marginal probabilities across the two samples at each pair.
Conditional swapping therefore gives independent fair signs on disagreements.
Outside the upper tail of the combined count the probability cost for each pattern is \(\exp(-c_\lambda nb)\).
The claimed \(\exp(O_d(n\log(2+b)))\) patterns would be affordable for every divergent \(b\).
Restricting to violating leaves then tests at least \(\omega^2 n^2\) pairs, and deleting \(o(nb)\) edges spoils a fixed positive multiple of \(b\) incidences at only \(o(n)\) additional leaves.
The plain cut case already works with \(\exp(O(n))\) pool choices.

**Closure and sources.** The missing bound is a mathematical input.
The cited estimate has a local proof but a weaker conclusion, and the scoped sources supply no verified stronger theorem here.
A repair needs either a proved or source-checked bound giving the stated growth for simultaneous choices, or a different proof of the required uniform incidences.
The relevant source check must include the dependence on the number of variables.
Independently recheck the revised argument, its dependencies and the two uses of incidences for the secondary and primary orientations.
The remaining linked interfaces support the uses described below.

### Sampling and exterior tests

The tilted difference has normalizing mass \((2+o(1))/n\) uniformly off the exceptional pairs.
The discarded small differences cost at most \(n^{-2}\), and the large ones are controlled by the uniform second-moment tails of the copies.
Thus \(s\mu^1/2\le O(bu_n^2)\mu\), so the residual law is positive and its mixture with the tilted endpoint gives the physical entry by total weight \(s/2\).
The separation of the two endpoints and the independence of the first candidate give the disk bound.
An endpoint above \(4u_n\) requires both copies above \(2u_n\) under the tilt, with weighted mass \(o(1/n)\) before normalization.
The first cutoff costs \(O(1/(nu_n^2))\).
These estimates justify the fixed eligibility lower bound.

Conditioning on one selected edge, the exponential tail at either endpoint gives expected discarded count \(O(nb e^{-c b})\).
The surviving changes have row and column sums of absolute values at most \(32bu_n=o(1)\).
Independent unselected copies under \(\mu^0\) dominate the original pair law by a factor \(1-o(1)\) from below.
This preserves the truncated difference lower bound and hence a variance lower bound of order \(1/n\), with second moment at most \(2/n\).
The short test needs no centering of \(\mu^0\).

For the schedule, let \(r_n\) dominate \(u_n^2\), the initial omitted fraction, the deterministic bad fraction, and \((\log n)/n\), with \(r_n\to0\).
Slow \(b\) gives \(br_n\to0\) and \(bu_n\to0\), so a deterministic \(m/n\) can lie strictly between \(r_n\) and \(1/b\) in asymptotic order.
This handles the \(O(nb)\) selected positions as well.
Truncation of the original squared entries at fixed height gives variance \(O(1/n)\) for their normalized sum and (L-off) controls the remainder.
The operator estimate transfers the resulting Hilbert–Schmidt bound to the base.
Here prescribed exceptional data are exposures of the original array, with the exterior conclusion on event (4) if data are fixed.

The short omission uses the base and candidate data without the surviving bits.
Freezing edges meeting it therefore preserves their product on the remaining graph.
The long test treats the actual change as conditionally independent of the unselected entries before sections, and the probe version uses fresh Gaussian columns after the omission.
These arguments allow finitely many letters and preserve the separate requirement (2a) for column-dependent spaces.

### Conditional returns and predictions

Fix \(\zeta=\epsilon^2/20\), the incidence constant \(c_\zeta\), then \(\omega'<c_\zeta\zeta/8\).
One can now choose the bad-row fraction and degree lower bound, then \(\gamma\), the reverse tolerance and the two sampling constants, all fixed before passing to large dimensions.
The uniform deleted symbol gives at most \(M(\gamma m_i+1)\) losses per conditional alphabet by ordering scores within each label.
Reversal preserves degree and the good-row test.
Using only unmarked alternatives gives denominator \(m_i-1\), whereas the deleted-symbol convention includes the original symbol and gives \(m_i\).
For \(f\) failed nontrivial alternatives the loss test uses \(f/m_i\le f/(m_i-1)\), and the ratio of weights is \(1+O(1/b)\).
Multiplying the averaged loss by \(4b\) and \(2/\gamma\) gives the claimed \(8\delta nb/\gamma\) bound.

The replacement draws miss a surviving mark with probability at most \(e^{-K_0\gamma a/8}\).
After \(K_0\) is chosen, bounding hits per row in expectation and using the \(4b\) cap makes the extra loss for a sufficiently large \(M_0\) arbitrarily small in units of \(nb\).
At a leaf the \(O_d((1+b)^d)\) neighbor lists are fixed before marking, so the exponential lower tails give a vanishing fraction of failed leaves even after conditioning on mass at least \(p_0\).
The total loss discards at most \(\zeta n\) further leaves at threshold \(c_\zeta b/8\).
For the center draws, prescribing \(j\) basis positions costs at most a constant times \((K_1/c)^j\) after summing their choices, while avoiding the remaining misses costs \(\exp(-c_\zeta K_1/8+o(1))\).
A maximum-volume basis in the actual span has all replacement coefficients bounded by one, including the empty basis at rank zero.
The exceptional leaves and pair count then give at most \(5\zeta n^2<\epsilon^2n^2\) misses.

The observation errors add to at most \(dL\) per leaf and \(d\sqrt n L\) in Euclidean norm.
Grouping by the common label, coordinate and replacement gives dimension \(O(n/b)\).
At fixed incident records the retention flags and the choice of omission or replacement at each used incidence cost at most \((2(M_0+1))^{4b|C|}\).
The subsets and the represented center cost at most \(n2^{O(n)}\).
The coefficients are determined by independence of the chosen list, with the vectors supplied independently for this enumeration.
This does not extend the count to adaptively supplied center vectors.

### Primary packets and reverse weights

The primary and secondary cuts use disjoint unordered pairs.
Successive distance selection keeps a positive fraction of ordered row tuples, with padding after the span stabilizes.
At a good primary row the exposed part of a uniform ordering leaves at least one quarter of the alphabet.
Independent inclusion at that fraction or higher, conditioned on the exact size, costs at most \(4b+1\) by the binomial mode bound.
The exponential lower tail still dominates the polynomial number of neighbor lists.
Averaging the ordering and injection restores the one-corner law before exclusions, whose probability is charged before the positive section.
For fixed numbers of rows and packet positions, the box lower bound depends on the mass and the grid widths, so packet length can be chosen next.
The basis failure decays exponentially up to a fixed polynomial in that length, and the injection and bounded partner errors are \(O(1/b)\) for fixed length.
For \(P\) packets and pool size at least \(cn\), the common-leaf choice uses fewer than \(cn/(2P)\) misses per packet as in [the primary alphabets](../../claims/Yin_C_F0769_v1.md#packets).

Freezing finitely many secondary leaves changes both symbol counts by bounded amounts, so the preliminary weights dominate the restricted weights up to a fixed factor.
For \(k\) distinct centers each ordered pair needs two distinct selected edges, even if leaves coincide between centers.
Before conditioning on the graph the cost after summing assignments is at most
\[
 n^{2k}(C'/b^2)^k(b/n)^{2k}=(C')^k .
\]
An extra conditional bound must hold on the prescribed pair records with the other pairs still under their original law.
Finally each leaf has total selection probability bounded by \(4b\cdot 8/(ab)\) across the centers.
Independence of the draws across centers bounds the expected number of collisions by \(O(n)\).
A positive probability of linearly many failures survives a sufficiently large linear collision cutoff.
Removing high-degree vertices and taking a greedy independent set then gives linearly many disjoint failed triples.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0773_v1.md#statement) | Full sparse sampling, return and observation assertions with exposure restrictions. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0773_v1.md#argument) | Mixture, eligibility, truncation, common omission and the two exterior ranges. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_F0773_v1.md#incidences) | Joint polynomial patterns, independent second sample and deletions. The growth estimate is unsupported. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_F0773_v1.md#returns) | Conditional quantile losses, reverse test and both sublinear pools under the incidence assumption. |
| [Finding](#finding) | [Menu](../../claims/Yin_C_F0773_v1.md#menu) | Error, dimension and number of possible spaces under the incident data restrictions. |
| [Finding](#finding) | [Primary and secondary products](../../claims/Yin_C_F0773_v1.md#primary) | Conditional packets, grids, common leaf, reverse weights and disjoint triples. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper independence, normalization and (L-off). |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0755_v1.md#statement) | Labels, scores, successful exchanges and common values in (1). |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0764_v1.md#statement) | Conditional data, (2), (2a), (3), (4) and permitted changes in both ranges. |
| [Finding](#finding) | [Probes](../../claims/Yin_C_F0764_v1.md#probes) | Freshness and restriction to the sampled member. |
| [Finding](#finding) | [Tilted sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Uniform cutoffs, normalization and endpoint domination. |
| [Finding](#finding) | [Center representation](../../claims/Yin_C_F0755_v1.md#centers) | Minor tests, fixed-data scope, covered draws and maximum-volume bases. |
| [Finding](#finding) | [Sign estimate](../../claims/Yin_C_F0409_v2.md#signs) | Actual dependence of (2) on total degree and variable count. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0630_v1.md#exchange) | Deleted-symbol convention and weights for nontrivial exchanges. |
| [Finding](#finding) | [Quantile](../../claims/Yin_C_F0755_v1.md#quantile) | Uniform deletion, ties and reversal on a fixed-degree row. |
| [Finding](#finding) | [Menu convention](../../claims/Yin_C_F0755_v1.md#menu) | Conditional coefficient enumeration and leaf restriction. |
| [Finding](#finding) | [Incident records](../../claims/Yin_C_F0716_v1.md#menus) | Independent pair records and exposure at deterministic centers. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0755_v1.md#pools) | Pair disjointness, both orders and freezing the primary centers. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_F0722_v1.md#point) | Successive distances and padding to fixed tuple length. |
| [Finding](#finding) | [Positive grids](../../claims/Yin_C_F0630_v1.md#grids) | One-corner law, fixed widths and injection cost. |
| [Finding](#finding) | [Primary alphabets](../../claims/Yin_C_F0769_v1.md#packets) | Packet length, missed leaves and common representation. |
| [Finding](#finding) | [Two leaves](../../claims/Yin_C_F0696_v1.md#reverse) | Weight comparison on prescribed records before sections. |
