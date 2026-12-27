---
author: Yin
---

# Almost sure convergence with prescribed diagonal paths

## Finding

On 2026-12-27T19:25 UTC an isolated agent independent of proof development reviewed the complete [candidate](../../claims/Yin_C_F0806_v1.md#decision-path-extension-candidate) for Yin.
The reviewer received the fixed claim, its specified inputs and the review scope, without development dialogue, author defenses or prior review findings.
The review checked all four criteria, the maximum at a fixed threshold, the exceptional sets and the simultaneous spectral application.
It uses the fixed probability and tail theorems below at their stated scopes and checks their application here, without reauditing their entire proofs.

**The argument proves the statement and the four tests.**
I found no mathematical gap requiring repair.
For every prescribed diagonal law and prescribed countable family the conclusion supplies an extension satisfying (1).
The tests for every extension still require verification on the array in question.
In particular, this finding leaves open the universal qualitative convergence question in Axis A.

### Conditional laws and quantifiers

The path and entry spaces are countable products of finite-dimensional Borel spaces.
The section probabilities are Borel by integration, and conditional expectations given the path or one coordinate admit Borel versions there.
At a fixed size and threshold let \(p=p_n(D_n)\) and let \(I\) be the proposed failure indicator.
Equation (5) gives \(\mathbb E[I\mid D_n]=p\), so the probability of choosing a side of mass zero is zero, including at \(p=0,1\).
On a side of positive mass, the first accepted independent trial is measurable and its law is the normalized restriction, by summing the geometric series.
An arbitrary default on failure to sample changes no law, even after taking the union over sizes.
Mixing the two restrictions given \(D_n\) with weights \(p,1-p\) restores the entire joint upper law \(\nu_n\).
The same mixture given \(D\) restores that law when \(q_n=p\).
Conversely, conditioning any extension first on \(D\) and then on \(D_n\) yields (5).

For a successful extension the conditional probabilities of the decreasing tail unions tend almost surely to zero by conditional monotone convergence applied to their complements.
They dominate all later conditional failure probabilities.
This proves necessity with (1) and supplies feasible functions of vanishing integral in (2) without it.
For sufficiency with (1) the exceptional path probabilities in the moving blocks are summable.
Without (1), the chosen \(v_j\) have summable expectations and hence tend to zero almost surely.
The denominator in the rescaling dominates \(p_n^{(j)}(D_n)\), so a zero denominator forces zero required mass and elsewhere the ratio is at most one.
In either case \(q_n\to0\) almost surely for the chosen threshold at each size.
One strictly positive common uniform draw therefore gives eventual success at thresholds tending to zero.
This constructs a single extension for convergence.
With (1), the conditional union bound proves the universal summability implication, while conditional independence makes the probability of no failures on a block at most \(\exp(-\sum p_n(D_n))\) there.
Divergence at one threshold on paths of positive measure consequently rules out universal convergence.

### Finite and infinite unions without (1)

For any extension the cost in (3) bounds the union by charging the diagonal hits once and each failure off its own hit set separately.
For the reverse inequality, omitting a left cell from a cover forces all its neighboring atoms into the cover, whose combined weight counts their union once.
This identifies the minimum cost for the partition.
The copy construction works because an uncovered copy in each endpoint group would leave their connecting edge uncovered.
Zero weight groups can be covered freely.
The alternating path argument gives a cover of matching cardinality, and the finite minimum of the linear cover costs is continuous in the weights.
Thus rational approximation from below and compactness of the bounded edge masses give the asserted real capacities.

Division by the positive atom masses, with zero used on null atoms, gives the integrated inequalities on cells and a total integral at least \(u_{M,N}\) at every refinement.
The bounded lists have a common weakly convergent subsequence in the finite product of the separable spaces \(L^2(\Pi)\).
Testing on indicators preserves the order bounds and testing on constants preserves the lower bound on the integral.
For a fixed size, the integrated inequality passes to the limit on its generating algebra by refinement.
Both sides are finite measures, so the sets satisfying the inequality form a monotone class and include all Borel sets.
This gives (6) without requiring an optimizing Borel cover.
Writing \(a=\mathbb E[h_n\mid D_n]\), the added length has conditional mean \(p_n(D_n)-a\) when \(a<1\).
On \(a=1\) both \(h_n\) and \(p_n(D_n)\) equal one almost surely.
The resulting circular intervals contain the original disjoint intervals up to endpoints and have exactly the prescribed conditional masses (5).
Their union attains the upper bound.

The finite constructions share \(\Pi\) and can use separate auxiliary draws in disjoint consecutive blocks.
The probability of the limsup of the block unions dominates the limsup of their probabilities, and every tail is bounded by \(u_M\).
This gives attainment at the chosen threshold without any independence of diagonal blocks.
A summable sequence of block costs gives both assertions in (4) by the tail union bound.
Conversely the probability of any late diagonal hit and the remaining series tail in (4) both tend to zero.
For constant prescribed coordinates the costs reduce to \(\sup_{n\ge M}p_n\) and \(\min(1,\sum_{n=M}^N p_n)\) in (2) and the finite part of (3), respectively.
The comparison with independent sizes follows threshold by threshold.

### Spectral conclusions

Within each size and color, independence and \(e^x\le 1+(e-1)x\) on \([0,1]\) give the displayed exponential estimate.
Its exponent is \(-an+o(n)\) for fixed \(a>0\), hence summable probabilities suffice under every diagonal coupling.
Intersecting over the colors and a countable sequence of \(a\)'s gives deterministic paths satisfying (D-trunc).
With the original product upper laws, deterministic diagonals preserve all within-size independence and (L-off).
The nested probability theorem thus gives the needed one-size probability limits separately on each such path.
No rate uniform in the path is needed.

Rank strata give Borel finite evaluations even at singular nodes, and the eigenvalue multiset is continuous as a function of the evaluated matrix.
Setting the logarithmic kernel to zero at \(w=z\) gives a Borel representative for disk integration, since each such singleton has zero planar measure.
One can likewise set the fixed target potential to zero where it is infinite, a planar null set by local integrability.
Measurable integration then gives Borel errors with the stated algebraic multiplicities, normalization \(1/(mn)\) and unit disk centering.
Real compactly supported tests with rational grid vertex values suffice by uniform approximation and the unit mass of the limiting Brown measure.
Integer radii and powers give all the asserted local norms by restriction and Hölder's inequality.
The deterministic summable bound on the truncated errors reduces convergence in probability to finite lists, and convergence of the sum to zero implies convergence of each term.
This justifies the single extension and common event for the countable family.

The radius and envelope transfer uses the original one-size laws in that extension.
It imposes no extra moment assumption on the individual frozen paths.
For each qualifying expression and prescribed admissible envelope the pathwise tail estimate permits continuous cutoffs for every dominated test on the weak convergence event.
Countable intersection suffices, including the uniformly bounded radius case with unrestricted continuous tests.

### Source check

Goemans's 2007 Handout 3, Theorem 1 on page 2, states the matching and vertex cover cardinality equality for bipartite graphs.
The finite graph of copies meets that hypothesis.
The source attribution is accurate, and the candidate proves the equality and the passage to real weights locally.
The source's later algorithmic proof was unnecessary for this check.
I found no unresolved substantive source attribution in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0806_v1.md#statement) | Prescribed law, condition (1), simultaneous weak and centered convergence and qualified ordinary and envelope conclusions. |
| [Finding](#finding) | [Four tests](../../claims/Yin_C_F0806_v1.md#tests) | Both quantifiers with and without (1), fixed-threshold maximum and (4). |
| [Finding](#finding) | [Conditional masses](../../claims/Yin_C_F0806_v1.md#argument) | Measurable reconstruction, zero masses, moving thresholds and conditional tests. |
| [Finding](#finding) | [Finite block](../../claims/Yin_C_F0806_v1.md#finite) | Weighted covers, refinement, weak limits and exact maximum. |
| [Finding](#finding) | [Infinite occurrence](../../claims/Yin_C_F0806_v1.md#infinite) | Compatible blocks, attainment and exceptional sets. |
| [Finding](#finding) | [Spectral application](../../claims/Yin_C_F0806_v1.md#brown) | Diagonal truncation, deterministic paths, Borel errors and simultaneous convergence. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of cross-size coupling question only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [Nested probability theorem](../../claims/Yin_C_F0799_v1.md#statement) | Evaluation conventions, normalization and probability limits on deterministic qualifying paths. |
| [Finding](#finding) | [Radius criterion](../../claims/Yin_C_F0620_v1.md#statement) | Input classes and almost sure ordinary disk norms given weak convergence. |
| [Finding](#finding) | [Envelopes](../../claims/Yin_C_F0620_v1.md#tests) | Almost sure growth conditions for the relevant class and zero exponent case. |
| [Finding](#finding) | [Tail transfer](../../claims/Yin_C_F0620_v1.md#transfer) | Applicability in the constructed coupling with its unchanged one-size laws. |
| [Finding](#finding) | [Unconstrained comparison](../../claims/Yin_C_F0600_v1.md#marginals) | Vanishing versus summable event probabilities without prescribed information. |
| [Finding](#finding) | [Goemans, Theorem 1](../../literature/pdf/Goe07--handout-3.pdf#page=2) | Bipartite matching and cover equality, checked for attribution. |
