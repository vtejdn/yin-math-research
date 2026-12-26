---
author: Yin
---

# Independent review of the summability test for bounded free inverses

## Finding

At 2026-12-26T13:06 UTC I completed an independent mathematical review of the [series candidate](../../claims/Yin_C_F0603_v1.md#decision-series-candidate) dated 2026-12-26T13:00 UTC.
I was a separate reviewing agent with no role in the development of the proof.
I read the fixed candidate, the listed inputs at the scopes below and the applicable rules, with no development discussion, author defenses or prior review findings.

**Verdict.** The proof establishes the one-size estimate, the equivalence for the universal guarantee, its sharpness with the added upper moment assumptions and the stated coupling and planar consequences.
I found no unresolved step requiring repair in this version.
I checked the entire candidate and the applicability of its fixed mathematical inputs, taking their established results as given.
This finding covers neither a fresh proof audit of those inputs nor completion of either exploratory Task.

### The random variables and the obstruction

Free injectivity excludes a shrunk subspace by the trace dimension inequality.
The tight flag uses deterministic changes of bases and gives strict noisy factors and invertible constant factors.
A union bound suffices even though the noisy factors use the same entries.
The compactness argument for an odd factor uses the bounded inverse of the full denominator.
At the limit with diagonal perturbations tending to zero, \(SA=\pm A^{\mathsf T}S^{\mathsf T}\) implies \(A\ker S^{\mathsf T}\subseteq\ker S\) for each \(A\) among \(D,B_1,\ldots,B_g\).
Equal dimensions and strict expansion force a normalized limit to be invertible, giving the excluded odd obstruction.
This part of the cited argument is independent of the sampling rate.
For the resulting common \(\eta\), the sum of bad-site probabilities is bounded by the sum of all diagonal truncated expectations divided by \(\min(1,\eta^2)\).
This is \(o(n)\), so the exponential moment of the independent bad-site count at one is \(\exp(o(n))\).
The resulting error is \(O(n^{-2})\), with onset allowed to depend on the diagonal laws.

For \(\theta_n>1\) the bound is trivial.
Otherwise capping \(p_n\) at \(3\log n/n\) gives \(\theta\le\theta_n+n^{-2}\exp(3\log n/n)\), and \(np^2=o(1)\) gives \(np\ge(\log n)/2\) for large \(n\).
For a marginal \(\mu\) with atomless mass \(a\ge p>0\), its normalized atomless restriction \(\nu\) leaves the probability law \((\mu-p\nu)/(1-p)\) for the residual draw.
This works also for \(a=1\).
The independent edge indicators can therefore have the common probability \(p\) regardless of the individual laws.

I include all diagonal values among the fixed data when conditioning on the residual draws, cell labels and masks, as permitted by the within-size independence.
Each positive-mass cell of \(\nu\) is infinite.
The determinant has degree at most \(2q\) in the two real coordinates of one entry.
Multilinearity in the monomial vectors and the zero mass of proper subspaces within each cell's feature space give the asserted zero-one law even for singular continuous measures.
The product identity can be tested on bases fixed for each of the countably many cells, so the resulting event for each mask is measurable in the fixed values.

### The graph estimates and the deletion allowances

For example \(d=10^{-3}\) satisfies \(d\log(4e/d)<1/50\) and \(d<1/6\).
The factorial sum in (4) is at most \(n^{d\log(4e/d)+o(1)}\), since the summands increase up to the indicated cutoff.
The factor \((1-p)^{n-l}\) differs from \(\theta/n\) by a factor at most two for \(1\le l\le10\).
Thus the Markov cost for \(t>n^{1/7}\) is \(O(n^{1/50-1/7}\theta)\).
For a simple path of length \(l\le6\) the two endpoint tests outside the path use disjoint edges with \(n-l-1\) opportunities each, even if both colors agree.
The path bound and the two-color bound together cost \(O(n^{2/50-1}(\log n)^6\theta^2)=O(\theta)\).
Isolation costs at most \(g\theta\), and the upper degree tail costs at most \(gn^{1+3(e-1)-D_*}\).
A core vertex loses at most one neighbor per color.
If that loss broke the minimum degree, the vertex and its lost neighbor would be two adjacent nearly low sites.

For each fixed surviving core the probability of a label deficiency at one vertex, color and part is at most \(n^{-(1-2/e)d_0}\) by the negative exponential moment at one.
The \(O(\log^2 n)\) dependency bound and the local lemma therefore apply for every fixed \(d_0=d/(4q)>0\).
Counting incidences gives initial part sizes at least \(2\tau |C|\).
For the small-set bound take \(1\le v\le\gamma n\) with \(3e\sqrt\gamma\le2\zeta\) and \(\zeta\log(1/\gamma)>16\).
The quoted bound sums to at most \(\sum_{v\ge1} n^{-4v}\) per color.
Neither estimate needs a sampling constant greater than two.

After choosing \(\beta\) as in the candidate, it suffices to take
\[
 q(2q^2+q+g+4)\delta<\beta/4,\qquad
 b>\max\{32q/\beta,32(q+1),2q+24h+2a_*\}
\]
with \(b\) integral.
The strict slack absorbs the ceiling and additive \(q^2\) for large regular orders \(n'\), and covers the unbordered requirements as well.
A rank witness with \(k_0^2\) or more ordered off-diagonal nonzeros uses at least \(k_0^2/2\) unordered pairs, of which at most \(bn\le m_0/10\) are in the first graph.
The second graph samples at least \(4m_0\) in expectation and at least \(2m_0\) with probability at least one half for large \(n\).
With the union and intersection fixed, the fair assignment of the remaining pairs gives the exponential cost in the cited count.
More than \(m_0/10\) marked edges in the first graph of a later assignment force at least one marked entry to vanish in its witness.
Thus the triangular polynomial evaluation bound applies with logarithm \(O(n\log\log n)=o(m_0)\), uniformly since \(m_0\) is of order \(n\log n\).
Extension by zero preserves rank and support and adds no deletion cost.
All orders used satisfy \(n'\ge n-4t\) and \(k_0\le\lceil\delta n'\rceil\).

For each exceptional site the three lists need \(3(2g-1)\) distinct additional sites.
Each choice has at least \(d\log n\) candidates before the bounded exclusions.
The groups lie within distance two of their respective exceptional sites.
A shared neighbor of two groups would give a path of length at most six.
Consequently the designated vertices cost at most one neighbor per vertex, and either type of pivot set costs at most \(a_*=2g+1\).
The bound \(t\le n^{1/7}\) gives \(t\le |C|^{1/6}\) and puts both border orders and all pivot sizes below \((n')^{1/3}\).

For the designated removals or the allowed overlaps, every part retains at least \(\tau n'\) vertices.
The available degree in each part and color is at least \(d_0\log n-3-a_*-b\ge d_0\log n/2\).
A failed expansion for \(1\le |U|\le\beta n'\) would give at least \(d_0 |U|\log n/4\) different edges after allowing double counting, on at most \((L+1)|U|\le\gamma n\) vertices.
This contradicts the small-set bound with \(\zeta=d_0/(4(L+1))\).
The maximum degree is \(o((n')^{1/8})\).
Expansion excludes small components, while the rank-one rectangle test excludes two components of size at least \(\lceil\delta n'\rceil\) or an independent set of twice that size.
This also gives the required connectivity and odd cycles after each permitted overlap removal.

### Conditioning on the core

At odd total order \(qn\), an invertible alternating family on the core would give transpose signs by following each color around an odd closed walk.
The diagonal equation at any good core site then contradicts (3).
Such a site exists because \(t\le n^{1/7}\) and at least \(n/2\) sites are good.
At even total order the parity test itself fails.
For \(t=0\) the deterministic unbordered criterion now rules out the identity.

For \(1\le t\le n^{1/7}\), the core mask with its internal minimum degree, the absence of edges within \(Z\) and the separate incident count conditions identify precisely \(Z\) and its low colors.
These events are disjoint and can include discarded samples.
Conditional on one such event the masks for different exceptional sites and colors remain independent, each subject to its own count restriction.
Within a mask only exchangeability is needed.
A prescribed neighbor has probability at most \(d\log n/|C|\) in the low color and at most \(2p\) otherwise.
Indeed the unrestricted degree has mean \(\lambda=|C|p\ge(\log n)/3\) and variance at most \(\lambda\), so the probability of falling below \(d\log n\le\lambda/2\) is at most \(4/\lambda<1/2\) eventually.

Whenever there is a surviving identity, its fixed core satisfies the overlap hypotheses.
All surviving identities in this conditional space have the same core data and admissible attachments with the same constants.
The common set therefore works across all of them even when the designated neighbors and lists vary.
With the advance data fixed there are finitely many masks, so one may bound the conditional sum pointwise before integrating over those data.
The union bound over at most \(gt(6q+2)t\) incident positions gives \(O(t^2\log n/n)\) without any conditioning on the separation or rank tests.
Summing costs \(O(n^{1/7-1}\log n\,\mathbb Et)=O(\theta)\).
This proves (1) with constants independent of the marginal laws.

### Quantifiers and necessity

For each fixed denominator and sequence of one-size laws, (1) gives vanishing marginal failure probabilities if \(\theta_n\to0\) and summable ones under (2).
The common-uniform coupling in the first case and the first Borel–Cantelli lemma in the second give the respective assertions.
Bounded free invertibility implies injectivity, so the planar theorem with the extra upper hypotheses applies along an almost surely cofinite set of sizes.

If the series diverges then so does the series of \(w_n\).
With \(A_n=1+\sum_{j=2}^n w_j\), the increments of \(\sqrt{A_n}\) are at most \(\epsilon_n w_n\) and \(A_n\le n\).
Raising the sampling rate to at least \(\log n/(2n)\) preserves the truncated weights eventually, and the discarded rates above \(1/2\) cost only a summable series.
The raw upper law has mean zero and second moment one, with normalized support shrinking to zero.
The prescribed normalized diagonal values three contribute at most \(\epsilon_n\) to the truncation average.
For \(Q(x)=x-3\) the free spectrum of \(s\) lies in \([-2,2]\), and a prescribed isolated site gives a zero row.
On the retained indices \(\mu\ge\epsilon_n w_n/2\) eventually, and a pair of sites uses \(2n-3\) distinct edges.
Hence \(\mathbb P(Y>0)\ge\mu/(1+2\mu)\ge\epsilon_n w_n/4\).
Independent sizes give infinitely many failures almost surely.
This single example for each divergent series negates the universal guarantee without asserting necessity for any particular fixed law or for existence of a coupling.
Finally \(np_n^2=o(1)\) in the proposed window gives \(\theta_n\sim 1/(n(\log n)^c)\), including divergence at \(c=1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Series test](../../claims/Yin_C_F0603_v1.md#statement) | All hypotheses, one-size bound, coupling quantifiers, planar consequence and logarithmic window. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0603_v1.md#argument) | Whole argument including strict blocks, diagonal smallness, thinning and cell conditioning. |
| [Finding](#finding) | [Low degrees](../../claims/Yin_C_F0603_v1.md#low) | Uniform lower tails, path counts, separation and core degrees. |
| [Finding](#finding) | [Graph properties](../../claims/Yin_C_F0603_v1.md#graphs) | Constants, rank, partitions, lists, deletions and overlaps. |
| [Finding](#finding) | [Conditional masks](../../claims/Yin_C_F0603_v1.md#conditional) | Parity exclusion, disjoint events, fixed common set and integrated bound. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0603_v1.md#sharp) | Arbitrary divergent subsequences, normalized example, second moment and window. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, diagonal truncation and the additional upper hypotheses. |
| [Finding](#finding) | [Rational tier](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse, eventual exactness and weak convergence. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Weak limit on all successful sizes for a fixed realization. |
| [Finding](#finding) | [Entry laws](../../claims/Yin_C_F0600_v1.md#marginals) | Cell identity test and marginal coupling criteria. |
| [Finding](#finding) | [Tight flag](../../claims/Yin_C_F0385_v15.md#blocks) | No shrunk subspace and factorization without independent factors. |
| [Finding](#finding) | [Small-site exclusion](../../claims/Yin_C_F0598_v1.md#domain) | Compactness and the odd obstruction under bounded free invertibility. |
| [Finding](#finding) | [Attachments](../../claims/Yin_C_F0602_v1.md#attachments) | Core and attachment hypotheses, total parity and one common hitting set. |
| [Finding](#finding) | [Unbordered product](../../claims/Yin_C_F0600_v1.md#statement) | Infinite cells and the alternating criterion when no site is exceptional. |
| [Finding](#finding) | [Graph sampling](../../claims/Yin_C_F0598_v1.md#sampling) | Labeling with given degree bounds and the small-set estimate. |
| [Finding](#finding) | [Bordered hypotheses](../../claims/Yin_C_F0601_v1.md#statement) | Rank parameter, expansion outside pivots, orders and degree ceiling. |
| [Finding](#finding) | [Bordered product](../../claims/Yin_C_F0602_v1.md#statement) | Graph requirements for each list and extra deletion allowance. |
| [Finding](#finding) | [Unbordered hypotheses](../../claims/Yin_C_F0600_v1.md#argument) | Deterministic rank, partition and deletion parameters. |
| [Finding](#finding) | [Rank count](../../claims/Yin_C_F0598_v1.md#sampling-rank) | Two graphs, assignment count, dimension estimate and changed sampling rate. |
| [Finding](#finding) | [Graph properties](../../claims/Yin_C_F0598_v1.md#graph) | Cut and component implications on the induced graphs. |
| [Finding](#finding) | [Noise equations](../../claims/Yin_C_F0598_v1.md#uniqueness) | Transpose signs for odd walks and invertible site matrices. |
| [Finding](#finding) | [Isolated sites](../../claims/Yin_C_F0598_v1.md#sharp) | Diagonal obstruction and pair isolation probabilities. |
