---
author: Yin
---

# Independent review of ordered star changes and polynomial column recovery

## Finding

At 2026-12-15T22:56 UTC I independently checked the full [F0471 v1 candidate dated 2026-12-15T22:54](../../claims/Yin_C_F0471_v1.md#decision-ordered-candidate) for Yin in a separate Codex context outside proof development.
I formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules, without prior findings, development dialogue or proposer defenses.
I then consulted the earlier reviews of the inputs and checked the exploratory reference as a locator only.

The ordered alternatives, simultaneous graph implication and polynomial consequence (4) hold under their stated hypotheses.
The members of \(\mathcal F\) without a certificate have mass less than \(n^{-B}\) in the original mark space.
Each certificate works for every indicated precision, source set, test family and assignment of losses.
The selected test can depend on these choices and works for all the cuts together.
Each qualifying edge uses one list, with its own set of parameters.
This review leaves the construction of comparison data and vectors in the random matrix model and completion of F0012 outside its scope.

### Ranking and the common pool

For fixed auxiliary labels, within each label the points whose upper tail has mass less than \(2\alpha\) form an upper segment of mass less than \(2\alpha\).
Inclusion of the full score tie at each level gives this bound also for atoms.
Outside these segments a deficient point has at least \(\alpha\) mass of forbidden matches.
The expectation of this latter mass over the original law and the auxiliary labels is bounded by \(e_n\) by summing (1) with weights \(P(x)P(y)\).
Division by \(\alpha\) gives (3) without independence of labels or symmetry of permission.

Exposing the marked degree, edges off the star and ordered positions outside one group leaves a uniform injection.
Conditioning on success and its cell preserves uniformity within that cell.
The score and relation refer to the resulting configuration, so pushing the law forward retains all multiplicities.
Under the cell law and its disintegration by the realized value \(j\), the union of the two deficiency events costs at most
\[
                 4M\alpha_n+2e_n/\alpha_n=o(1).
\]
Here \(M\) is fixed and \(e_n/\alpha_n\le e_n^{2/3}\), including zero error.
This bound is taken before discarding light marginals or imposing success at other groups.
The total mark bound is visible on each fiber, so the sum of the conditional expectations on that bound is \(o(b_n n)\).
The extra discard of at most \(\rho b_n n/8\) with high conditional probability fits alongside the earlier losses at tolerance \(\rho/2\).

Conditioning on the retained \(j\) gives atom bound \(n^{1+\gamma-(1-\gamma)(r+1)}\le n^{-(1-3\gamma)r}\) on \(r\ge1\) remaining positions.
In the unconditioned law, excluding \(j\) on all free positions costs at most \(kn^{-1+\gamma}=o(\alpha_n)\).
Thus both restrictions to permitted weak increases leave mass at least \(\alpha_n/2\) in their respective laws, yielding the exponent \(1-4\gamma\) after normalization.
For the trial pool the normalized second moment excess is then \(O_k(n^{4\gamma-\delta/2})=o(1)\) by summing over overlaps, and it is zero with no remaining free positions.
The repeated trials in F0430 cover both laws at all retained positions with positive probability within the size bound.
The common fixed positions cancel, leaving \(+1\) at \(j\) and at most \(2k\) other signed differences in the pool.
Each alternative is compared with the original member separately.

### Recovery and validation

Fixing the moves before the split gives mean missing count at most \(\rho Dn\) in the first graph.
The conditional probability of at most \(2\rho Dn\) missing moves is at least \(1/2\).
With the total edge bounds, the sum of the two normalized loss counts over tests is at most \(24(4+4)=192\), so a single test satisfies both loss bounds since \(192/m_0<\rho\).
The cap nets need values only on good sites.
Deleting both orientations for unavailable moves and removing small wedges cost at most \(7\rho Dn\) ordered edges, leaving the cut coefficient \(0.3\) since \(7\rho<0.05\lambda^2\).
For \(n'=\lfloor un\rfloor\), the vertex loss \((\varepsilon+3\lambda)n\) is below \(0.01n'\), the degree cap \(3uD\) is below \(4D'\), and the sparsity bound \(uD/2000\) suffices up to \((\log n')^6\).
Also \(\lambda'n'\ge\lambda n\) and \(D'/(4n')\le0.3D/n\) eventually.
Any required neighbor set lacking a transverse pair would lie in the cap about one of its normalized directions, contrary to \(\rho<10^{-5}u\).

Projection divides the input wedge by a norm at least \(c\).
The offset coefficients are fixed signed weight ratios, of modulus at most \(n^{2C}\), even for pool sites outside the recovered set.
The number of complex pool coordinates is at most \(2n^\delta\le\sqrt{n'}\), and one fixed \(A\) covers the number of candidates and all size bounds in F0470 since \(\log n'=\log n+O_u(1)\).
For \(j=3,16\) the ratio
\[
             \frac{n'/(2(\log n')^j)}{n/(\log n)^j}\longrightarrow u/2<1
\]
verifies the lower threshold for \(t\) and the upper bound on the loss respectively.
After losing at most \(\lambda'n'\) more sources, at least \(n'-6\lambda n\) remain.
Any set of at least \(\lambda n\) deficient retained targets would average at least \(D(0.35(u-1/n-6\lambda)-3\rho/\lambda)>10^{-5}D'\) valid incoming moves from them.
The cap argument supplies transverse pairs for the other targets, including omitted sources.
F0470 allows this extension with just the incoming relations and at most \((4D)^2\) possible pairs per target once the edge lists are fixed.
It leaves at most \((\varepsilon+4\lambda)n<6\lambda n\) omissions.

For each fixed proposed test and \(t\), the sampling error per candidate is at most \(e^{-s\zeta^2/2}\), sufficient for \(n^2(2n+1)^K\) candidates.
Uniformity over \(t\) in the graph probability follows from the records of F0470.
Only the first graph is exposed, with all possible labels for its directed edges counted once across samples.
The \(\exp(O(n))\) choices per sample, including the recovery records, give \(\exp(O(n\log n))\) possibilities overall.
In a small recorded intersection with a cut, the required unordered second graph count is at least \(\eta^2 b_n n/16\) against conditional mean at most \(2b_n n^{1-\chi}\).
The tail exponent of order \(b_n n\log n\) dominates all choices even for arbitrarily slow divergence of \(b_n\).
In each cut the marginal edge bound gives at least \(\eta^2 b_n n/4\) ordered second graph edges, of which at most \(2\rho b_n n\) lack a move or lose the selected test.
Averaging the marginal incidence bound of \(30\lambda b_n n\) per sample charges at most \(60\lambda b_n n/\zeta\) edges for insufficient joint coverage.
Since \(2\rho+60\lambda/\zeta<\eta^2/8\), the remaining second graph edges force the asserted list size in every cut.
The two implications for pass records then give the measured conclusion with the same candidate per edge.

The unconditional graph and validation failures are \(o(n^{-B})\), so after conditioning on any qualifying event they still leave room for the split of probability at least \(1/2\) and the high conditional probability of the pool construction.
Restriction to the failing members preserves (1), the scores and the permitted pairs between retained members.
Any certificate there would work in the full event, giving the strict exceptional mass bound.
In the finite Borel version, a violation of the directional count persists on an open set of unit directions, so a countable dense set suffices.
Finite choices and integration test the other premises and conclusions, with Borel enumeration of records available from F0470.

### Polynomial consequence and sources

At \(z_*\), each missing or exceptional count is below \(0.01|S|\), so F0431 supplies two disjoint sets inside \(S\), each of size at least \(|S|/5>\eta n\), with transformed cross wedges bounded below by some fixed \(d>0\).
The unrestricted annulus mass of each measured test is at least \(0.9(1-\zeta)>1/2\).
The signed coefficients are constant in \(z\).
Removing the right multiplier gives the exponent \(t-g-2l\) for the measured wedges and the lower bound \(de^{-2l}\) at the anchors.
Thus F0469 applies with height \(2l+\max(0,-\log d)\).
Its remaining loss \(O(1+n^{1-c'}+\log n)=o(g)\) gives (4) with a fixed \(C_*\), without an upper bound on \(t\) or \(l\).
The unused axes number at most \((\varepsilon+3\eta)n\) and the dimension is at most \(2\eta^{-1}n^{3/50}\le n^{1/10}\) eventually.

I found no unresolved substantive source input for the new deductions.
I used the earlier findings below at their unchanged scopes, including the statement-level external checks for F0470.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered alternatives](../../claims/Yin_C_F0471_v1.md#statement) | Entire statement, fixed comparison data, order of choices, simultaneous implication and exceptional probability. |
| [Finding](#finding) | [Rank and injection argument](../../claims/Yin_C_F0471_v1.md#proof) | Full proof of (3), both conditional laws, discarded mass, projections and common pool. |
| [Finding](#finding) | [Graph argument](../../claims/Yin_C_F0471_v1.md#graph) | Split, selection of a test, recovery, extension, validation, restriction and Borel scope. |
| [Finding](#finding) | [Polynomial consequence](../../claims/Yin_C_F0471_v1.md#columns) | All hypotheses and proof of (4), including both coordinate changes and dimension. |
| [Finding](#finding) | [Graph implication](../../claims/Yin_C_F0438_v1.md#statement) | Parameters, source and test quantifiers, losses and good sets. |
| [Finding](#finding) | [Marked edges](../../claims/Yin_C_F0430_v1.md#statement) | Graph, orientations, fixed weights, signs and candidate lists. |
| [Finding](#finding) | [Constants and split](../../claims/Yin_C_F0438_v1.md#moves) | Tolerances, conditioning and selection of one test. |
| [Finding](#finding) | [Uniform injections](../../claims/Yin_C_F0430_v1.md#moves) | Cell construction, marginals, exceptional counts and repeated trial pools. |
| [Finding](#finding) | [First graph](../../claims/Yin_C_F0438_v1.md#graph) | Uniform estimates, deletion, rescaling to the sources and incoming pairs. |
| [Finding](#finding) | [Graph conditions](../../claims/Yin_C_F0429_v1.md#statement) | Degree, sparsity, size and ordered cuts imported by F0470. |
| [Finding](#finding) | [Regular recovery](../../claims/Yin_C_F0470_v1.md#statement) | Threshold and size ranges, shared labels, extra sites, products and measurability. |
| [Finding](#finding) | [Graph validation](../../claims/Yin_C_F0438_v1.md#count) | Conditional tail, marginal bounds, coverage and sampling. |
| [Finding](#finding) | [Restricted certificates](../../claims/Yin_C_F0435_v1.md#rates) | Finite Borel applications only. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0469_v1.md#statement) | Disk enlargement and probability before restriction. |
| [Finding](#finding) | [Row separation](../../claims/Yin_C_F0431_v1.md#panels) | Two separated sets within the source set. |
| [Finding](#finding) | [Polynomial recovery](../../claims/Yin_C_F0469_v1.md#columns) | Incidence, height, coordinates, subspace and error. |
| [Finding](#finding) | [Pool review](Yin_R_F0434_v1.md#finding) | Unchanged injection, concentration and trial estimates. |
| [Finding](#finding) | [Source graph review](Yin_R_F0442_v1.md#finding) | Unchanged graph properties, loss counts and validation. |
| [Finding](#finding) | [Regular recovery review](Yin_R_F0474_v1.md#finding) | Uniform record construction, extensions and its stated source checks. |
| [Finding](#finding) | [Projection review](Yin_R_F0435_v1.md#finding) | Separated row sets under the cap hypothesis. |
| [Finding](#finding) | [Annulus review](Yin_R_F0473_v1.md#finding) | Uniform polynomial transfer, division and coordinate changes. |
| [Finding](#finding) | [Ordering proposal](../../ledger/Yin_L_F0080_v11.md#ordered) | Context locator only, no premise used. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A context only, no completion assessment. |
