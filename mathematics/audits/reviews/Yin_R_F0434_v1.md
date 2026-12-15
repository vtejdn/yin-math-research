---
author: Yin
---

# Common row changes and simultaneous tests on a sparse graph

## Finding

At 2026-12-15T19:43 UTC I completed an independent check of the [candidate dated 2026-12-15T19:41](../../claims/Yin_C_F0430_v1.md#decision-changes-candidate) in a separate Codex context outside proof development.
I formed my initial findings from the candidate, the deterministic recovery and counting argument, the Task contract and applicable rules before consulting the two cited ledger passages and the earlier review of recovery.
I received no development dialogue or proposer defense.

The full implication holds with the stated quantifiers.
The successful marked set, pool and moves can be fixed before the parameter space or vector family is chosen.
For each admissible family the resulting edge set and one list per edge work for all the large cuts at once.
The resulting tests need neither a corresponding mark nor a common event of parameters across edges.
This finding does not establish the vector hypotheses in a matrix model or assess completion of [F0012](../../tasks/Yin_T_F0012_v4.md#contract).

### Conditional changes

The exposed degree and ordered positions outside a group leave equal probabilities for all injections, since the incident bits have a common parameter and no other row order has been exposed.
Success restricts this uniform law to the successful injections.
The index of a full group and the total number of marks are visible on its fiber.
Thus the small success fractions cost at most \(n^2 n^{-B-5}/\mathbb P(\mathcal F)\le n^{-3}\) conditionally, and discarded cell remainders cost at most \(n^2 n^{-5}\).
The exceptional degree and mark counts have superpolynomial tails even after the factor \(n^B\), by comparing the low degree rows with at most \(n^{2-\omega}\) unordered trials and each single row with at most \(n\).

Fixing \(r\) coordinates at an excessive atom multiplies the density by more than \(n^{\gamma r}\).
The initial density in each extraction is at least \(n^{-2\omega k-B-10}\), so the fixed fraction is at most \(2\omega/\gamma+(B+10)/(k\gamma)<\rho/16\) for large fixed \(k\).
Within each cell the light values at any free position have total mass at most \(n^{-\gamma}\).
Summing on the visible mark count restriction gives the stated expectation without conditioning on other groups having good cells.
The low degree rows, light values and fixed positions together lose at most \((1/8+1/8+4/16)\rho b_n n\) with high conditional probability, leaving room for the incomplete groups since \(k/b_n\to0\).

For a retained \(j\), division by its marginal probability costs at most \(n^{1+\gamma}\), leaving exponent \(-(1-\gamma)r+2\gamma\le -(1-3\gamma)r\) on the other free positions.
Forbidding \(j\) everywhere in the second word costs a factor at most two, and the fixed positions already avoid it by injectivity.
For overlap \(r\) of two independent free value sets the pool probability is \(p^{2f-r}\).
The atom bounds give a normalized second moment excess \(O_k(n^{3\gamma-\delta/2})=o(1)\), also valid for \(f=0\).
Independent trials reduce the failure probability for each law to at most \(n^{-10}\), while the expected union size is \(O(n^{\delta/2}\log n)\).
This covers both laws at every retained position in both orientations.
Fixed entries cancel, leaving \(+1\) at \(j\) and at most \(2k\) other signed differences in the union.
Existence for the augmented sample implies existence for its marked set, where one can choose a system by finite ordering.

### Graph estimates and recovery

The split gives independent three-way outcomes on unordered edges with probabilities \(D/n,(b_n-D)/n,1-b_n/n\).
Only the first graph is exposed for the conditional second-graph estimate.
For the marginal graph estimates, each ordered sum has unordered weights at most two even on overlapping cuts.
Dividing the weights by two and using convexity of the exponential gives the Bernoulli tail bounds with half the original means.
The first cut threshold is at most \(7/8\) of its mean, and the degree sum threshold on \(\lceil\lambda n\rceil\) sites is at least four times its mean.
For sufficiently large fixed \(D\) these tail bounds remain exponentially small after the union over all choices.
The small-set bounds sum to \(o(n^{-B})\) since their terms are at most \(n^{s(1-D/1000+o(1))}\) uniformly for \(1\le s\le(\log n)^6\).

The net error \(c/8\) puts every cap in (5) inside a labeled set whose actual wedges at the direction label are below \(5c/8\).
Thus each assigned set has size at most \(\varepsilon n\), including when the exceptional sites choose different directions.
The weighted upper tail at \(\sigma D\lceil\lambda n\rceil\) dominates the exponential growth in the number of labelings since \(4\varepsilon<\sigma\lambda/100\) and \(D\) may depend on \(c,C\).
For the second graph the cut means exceed \(0.3\eta^2 b_n n\) eventually and the unordered incidence threshold is \(10\lambda b_n n\) against mean at most \(4\lambda b_n n\).
Both bounds hold simultaneously over all subsets with failure probability \(o(n^{-B})\) since \(b_n\to\infty\).

The ordered edges missing moves are fixed before the split, so their expected first-graph count conditional on a marked set admitting the construction is at most \(\rho Dn\).
The probability of staying below or at twice this bound is at least one half, enough to intersect the simultaneous high-probability properties given success.
Deleting both orientations costs at most \(4\rho Dn\).
Each remaining site loses fewer than \(\sigma D\) outgoing edges to small wedges by normalizing its own vector.
Hence \(4\rho+\sigma=0.005\lambda^2\) preserves the required cuts.
If every pair in a subset of at least \(10^{-5}D\) neighbors had wedge below \(c^2/4\) in modulus, the subset would lie in the cap about the direction of any of its members, contradicting (5) since \(\sigma<10^{-5}\).
The remaining vertex count exceeds \(0.99n\), and the degree and small-set bounds persist.
Complex orthogonal projection gives residual at most \(e^{-10\alpha n}/c\le e^{-8\alpha n}\) in each direction.
The norm bounds on the offsets and multipliers and the determinant lower bound \(c^2/4\) therefore meet the recovery hypotheses for a fixed sufficiently large \(A\).

### Simultaneous validation

For each enumerated pool there are \(2|U|\le2n^\delta<\sqrt n\) extra complex variables per sample.
The coefficients of all lists are fixed by the deterministic weights and pool, including when pool sites are omitted by recovery.
The first graph after degree deletion can be extended by isolated sites to \([n]\).
Each of its ordered edges has just one move label wherever used across samples.
Thus the joint count covers every sample subgraph and choice of used vertices with at most \(\exp(O_{A,D}(n\log n))\) records per pool.

For a small recorded intersection, the ratio of the required unordered count to its conditional mean is at least \(\eta^2 n^\chi/32\) when the mean is positive.
The tail exponent has order at least \(b_n n\log n\), dominating the record count and the \(2^n4^n\) pool and cut choices even for arbitrarily slow divergence of \(b_n\).
This uniform estimate precedes conditioning on success and any selection of vectors.
For a given admissible family, the log moment generating function of a centered Bernoulli variable has second derivative equal to the variance under exponential tilting, hence at most \(1/4\).
Deviation by \(\zeta/2\) therefore costs at most \(e^{-s\zeta^2/2}\) per list, sufficient for all \(n^2(2n+1)^K\) lists.

At most \((\varepsilon+3\lambda)n\) sites are omitted per sample.
The first implication in the joint count forces each second-graph move to pass on every sample using both endpoints.
Averaging omitted incidences loses at most \(40\lambda b_n n/\zeta\) edges, and \(\rho+40\lambda/\zeta<\eta^2/8\).
The surviving count forces the recorded intersection to have size at least \(n^{2-\chi}\).
For each such edge the same label passes on the required sample fraction, so the second implication and the sampling estimate give (4).

### Sources and limits

The ledger passages identify the cell construction and the proposed extra conditioning.
The candidate proves the estimates it needs directly.
I checked the application against the [selected recovery result](../../claims/Yin_C_F0429_v1.md#decision-graph-reviewed) and used its [independent review](Yin_R_F0433_v1.md#finding) for the unchanged reconstruction and polynomial sign count.
I found no unresolved source input for the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0430_v1.md#statement) | Constants, probability, fixed moves, arbitrary measurable families, all large cuts and one list per edge. |
| [Finding](#finding) | [Moves](../../claims/Yin_C_F0430_v1.md#moves) | Full proof beginning with the conditional fiber laws, cell losses, two word laws and simultaneous pool. |
| [Finding](#finding) | [Graph samples](../../claims/Yin_C_F0430_v1.md#graphs) | Splitting laws, ordered cuts, degree, local sparsity, caps and incidence estimates. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0430_v1.md#validation) | Sampling quantifiers, fixed records and conditional tail union over all choices. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0430_v1.md#application) | Simultaneous choice, thinning losses, recovery, omitted sites and population tests. |
| [Finding](#finding) | [One-position proposal](../../ledger/Yin_L_F0080_v7.md#pool) | Origin of the additional conditioning on a realized label. |
| [Finding](#finding) | [Injection argument](../../ledger/Yin_L_F0080_v3.md#fibers) | Cell extraction and shared-value second moment as reproduced in the candidate. |
| [Finding](#finding) | [Single-sample recovery](../../claims/Yin_C_F0429_v1.md#statement) | Graph, norm, residual, transversality and omission hypotheses and conclusions at each sample. |
| [Finding](#finding) | [Joint count](../../claims/Yin_C_F0429_v1.md#samples) | Fixed graph, variable and label budgets, sample choices, record count and both test implications. |
| [Finding](#finding) | [Recovery review](Yin_R_F0433_v1.md#finding) | Prior independent coverage of the unchanged deterministic argument and sign estimate. |
