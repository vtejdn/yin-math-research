---
author: Yin
---

# Quadratic identities and maximal ranks for prescribed unitary groups

## Finding

At 2026-12-20T19:17 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A1012_v1.md#statement) and [argument](../../claims/Yin_C_A1012_v1.md#argument) in the revision registered at 2026-12-20T19:13 UTC.
The reviewer had no role in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the human scope for this initial review.
No proposer discussion or earlier finding on this claim was used.
I found no mathematical gap in either equivalence or the examples.
This concerns the rank question within [A0009](../../tasks/Yin_T_A0009_v1.md#contract), without assessing completion of the broader Task.

### The diagonal letter and the obstruction

With identity transport at each edge, [C1003](../../claims/Yin_C_A1003_v1.md#the-ambient-rank-comparison) covers rectangular matrices, inverse letters and affiliated coefficients.
The [Haar model in C1010](../../claims/Yin_C_A1010_v1.md#a-criterion-with-three-conditions) has zero conditional atoms as required by [C1008](../../claims/Yin_C_A1008_v1.md#data-and-comparison).
Every internal evaluation respects the commutations and the prescribed coefficient rank.
In (2) only a return to the same leaf requires centering of a diagonal coefficient, precisely what the block expectation supplies in the [tree rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph).
An interior expectation can be moved through the power in both evaluations and shortens the word even at cancellation.
The matrix units recover arbitrary words with the factor \(1/g\), including for repeated subalgebras.

Write \(P=I-q\).
In (3), \(\psi(hVh)\) commutes with \(r\) by intertwining.
It also commutes with \(PVP\) since it lies in \(PD\) and both \(P\) and \(V\) commute with \(D\).
Thus the identity holds even when \(q\) fails to commute with \(V\).
Trace pairing against \(D\) kills \(w=qwP\) and its adjoint.
After using \(rw^*=w^*\), the three separators of \(R^*L\) are \(w,w^*,w\).
In \(L^*L\) the centered part of \(S\) gives zero for the same reason.
The next split gives the displayed expression (4).
By [C981](../../claims/Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) the positive compression \(w^*E_D(S)w\) has support \(r\), and the support of its expectation dominates \(r\ne0\).
This makes (4) positive.
Some scalar entry therefore separates the evaluations with just two positive occurrences and bounded coefficients.

### The two summands

For (5), the [source restriction in C1010](../../claims/Yin_C_A1010_v1.md#necessity-on-the-full-unitary-groups) works on \(cQ\).
A noncentral source gives an off-diagonal polar part, and a central source contains a noncentral projection in its nonabelian summand.
Faithfulness keeps the restricted intertwiner nonzero.
The choice of \(t\) gives \(t^*P=t^*\) and \(wt^*\ne0\).
Hence \(wt^*\) intertwines into \(PD\) with target unit \(P\psi(q)\) before the [faithful cut](../../claims/Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence).
An embedding in the abelian part would already use a corner of the original target because \(a,e\in Z(D)\).

I inspected [C1011](../../claims/Yin_C_A1011_v1.md#disjoint-corners) directly at its initially open revision of 2026-12-20T19:10 UTC.
For [different units](../../claims/Yin_C_A1011_v1.md#passing-to-subalgebras-with-different-units) the extra diffuse tensor summand cannot intertwine into the constant target by the weakly vanishing exponentials and the positive fixed expected support.
On the original summand a nonzero slice followed by the faithful cut either gives the prohibited embedding or a scalar corner, excluded by diffuseness.
This permits the finite tests at every smaller projection.
In the abelian argument the diagonal compressions converge to the commutant expectation.
Removal of that diagonal permits the disjoint corner tests, and inequality (5) there forces the infimum of the partition sums to be zero.
Polarization and independent phases give the simultaneous powers.
In [the extension argument](../../claims/Yin_C_A1011_v1.md#extending-a-partial-isometry) the block diagonal trace norms add over the partition, as do the costs of compressing a mean by central pieces.
The bound \(2N/\delta\) therefore selects one piece before the single occurrence test, and the final remainder costs at most \(n\delta\).
For [maximal abelian inclusions](../../claims/Yin_C_A1011_v1.md#maximal-abelian-inclusions), the positive lower bound on the central trace of \(r\) bounds the number of disjoint pieces with common central support.
A maximal family supplies an abelian projection equivalent to the corresponding cut of \(r\).
The resulting partial normalizer swaps disjoint corners, and a moving unitary normalizer conversely yields the forbidden cut.
These checks cover the inputs to C1012 and exclude the separate ultraproduct assertion of C1011.

### Outside coefficients and recombination

On \(c\ne0\), (5) excludes an embedding into \(cD\) inside \(c\mathcal M c\).
This gives the type II corners and [dyadic Haar coordinate](../../claims/Yin_C_A1010_v1.md#choosing-the-spectral-laws).
Both \(s^{k_j}\) and \(cy_jc\) at interior positions are centered there.
A single new occurrence in [C1004](../../claims/Yin_C_A1004_v1.md#gaining-a-fixed-fraction) needs the global estimate with arbitrary outside products.
C1011 (3) supplies it for \(cQ,D\), also for adjoints by including the reversed pairs of adjoints.
For multiple occurrences the intervening \(Z\) lies in \(c\mathcal M c\).
The original enlarged endpoint list controls \(fZf\) and \(v^*Zv\) in C1004 (5), and restriction to \(cD\) leaves the expectation on that corner unchanged.
The ratio \(\varphi(q)/\varphi(p)\) survives normalization.
Thus external factors only multiply the compressed product by contractions.
In [the iteration](../../claims/Yin_C_A1004_v1.md#filling-the-support) each centered replacement stays inside the corner, and its error of at most \(2\alpha\) in trace norm gives the same recursion (6) of C1004.
This validates the quarter gain and full support for the larger target.

Choose \(b\) first for the finite list of pure terms and intervening words.
Compression at the outer ends by \(a\) is allowed, and a lone centered coefficient stays centered by bimodularity.
Telescoping the subtracted means costs arbitrarily little uniformly in \(u\).
After cycling, one \(u\) power needs only the scalar test.
With two or more powers the mean of the closing coefficient pairs against a word with identity endpoints and at least one centered interior coefficient.
Its centered remainder is an allowed endpoint in C1011 (2).
The finite tests therefore combine with the original trace weights, including either single nonzero summand.

### Ranks, quantifiers and minimal projections

The [Gram law argument](../../claims/Yin_C_A1009_v1.md#realizing-the-trace-in-the-limit) gives the correct lower bound on the liminf along the approximating net by continuous approximation from below on a common compact interval.
Rank truncation costs at most the sum over coefficient occurrences in each evaluation.
Greatestness gives the opposite bound on each internal rank.
Thus trace approximation implies 3, while \(4\Rightarrow3\Rightarrow2\) uses a singleton and faithfulness.

For [simultaneous attainment](../../claims/Yin_C_A1009_v1.md#simultaneous-attainment) the partition projections and the selfadjoint differences in coordinate \(i\) belong to \(Q_i\), whereas the rank comparisons take place in \(M\).
The [finite partitions](../../claims/Yin_C_A1011_v1.md#one-occurrence-with-several-powers) require no commutativity for this use.
Each selfadjoint direction costs at most twice the trace of its piece in \(M\), so the loss \(2Cp\delta\) in [C975](../../claims/Yin_C_A0975_v1.md#removing-at-most-one-direction-per-parameter) can be kept below each compact parameter margin.
The Cayley maps act separately within the prescribed algebras.
The countable open conditions work in both topologies, and fixed coefficient graphs add a constant kernel dimension before uniform rank approximation.
Thus arbitrary complex constants remain available after selecting the tuple.
The [projected equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and [rank completeness](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) give both isomorphisms fixing \(E\).
The stronger attainment implies 3 by including each finite coefficient list.

Under (1) a minimal \(q\) must be central in the amplification, since any nonzero off-diagonal polar part intertwines its scalar corner.
Matrix units exclude this for \(g\ge2\).
For \(g=1\), \(|\tau(qu_1)|=\tau(q)>0\) rules out the trace limit.
Taking \(\lambda\) equal to the scalar of \(u_1\) on \(q\) after selecting the tuple gives positive nullity for \(x_1-\lambda I\), which has full Haar rank.
The central minimal pieces are countable, and any embedding on the remaining summand lifts to the original target.
The reduced law restricts by centrality.
On each minimal piece the conditional Fourier coefficients give Haar measure over \(qMq\), so [C1007](../../claims/Yin_C_A1007_v1.md#the-largest-loss-of-rank) applies to all compressed Laurent matrices.
The countable exceptions on each circle leave choices within a common arbitrarily small norm tolerance.
The weighted sum of the corner ranks then attains the full rank on the list.
[Lower semicontinuity](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) gives the common \(G_\delta\) by strict rational lower bounds.
The scalar example has only the trivial cuts and exhibits exactly this distinction.

### Sources and limits

I found the source coverage adequate at the uses checked.
I used [Pop14, Theorems 1.4(2) and 1.5](../literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) for local quantization and nonembedding, [AP18, Proposition 5.5.2](../literature/AP18/readme.md#corners-and-projections-in-finite-algebras) for comparison of abelian projections and [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite-tracial measure continuity and completeness.
I checked the recorded statements and their applicability without re-auditing the original source proofs.
No arbitrary-corner patching assertion of Pop14 is required.
The assessment of C1011 remains with its own decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1012_v1.md#statement) | Both full equivalences, both topologies and closures, the maximal abelian specialization, minimal projections and the scalar example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1012_v1.md#argument) | Entire proof including the amplified quadratic calculation, both parts of (5), global target in (6), mixed words, rank and parameter limits and atomic summands. |
