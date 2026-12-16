---
author: Yin
---

# Exponential precision for labeled star changes and two analytic columns

## Finding

At 2026-12-15T21:16 UTC I completed an independent mathematical check for Yin of the [F0449 v1 candidate dated 2026-12-15T21:14](../../claims/Yin_C_F0449_v1.md#decision-precision-candidate).
I worked in an isolated Codex context outside proof development, using the candidate, applicable rules, mathematical inputs and Task scope.
I formed my initial findings before consulting the cited ledger passage and the reviews of the inputs.
I received no development dialogue or proposer defense.

Both the graph implication (1) and the full-disk estimate (2) hold for sufficiently large \(n\).
The graph constants work throughout the stated range for any one sequence of thresholds fixed before marking.
The exceptional probability is less than \(n^{-B}\) in the original law for that choice.
The certificate works for all the permitted source sets, families and assignments of lost tests, with the successful test allowed to depend on them.
That one test works across the cuts and gives the fixed subspace under the additional analytic hypotheses.

### Recovery and its two error budgets

The labeled fibers, choice of moves before splitting, and graph estimates of F0438 are independent of the numerical wedge tolerance.
The normalized loss counts sum over tests to at most \(24(4+4)=192\), so \(192/m_0<\rho\) gives one test within both budgets.
With \(D'=uD,\ \lambda'=2\lambda/u\), the retained sources meet the F0429 size, degree and small-set conditions.
The loss of at most \(7\rho Dn\) ordered edges preserves the cut lower bound since \(7\rho<0.05\lambda^2\) and \(D'/(4n')\le0.3D/n\) eventually.
The cap bound and \(\rho<10^{-5}u\) supply the transverse pairs also for subsets of incoming neighbors.
Projection costs at most \(1/c\) on the wedge error, with offsets of norm at most \(Kn^{3C}\) even for omitted pool sites.

At direction error \(h\), the residual for an incoming line has bound \(\|w_i\|\xi+|r_{ij}|h\|t_i\|\), where \(w_i\) is the available direction.
The transverse determinant stays bounded away from zero for \(h\le Q^{-1}\).
Two weak arrows thus give \(Q(e^{-\sigma}h+\xi)\), including at zero multipliers.
For propagation across a strong arrow the denominator differs from \(r_{ij}(t_j\wedge t_i)\) by at most a polynomial times \(h+\xi\).
Both line residuals at the desired source are polynomial times \(h+\xi\), so \(h+\xi\le Q^{-1}e^{-\sigma}\) suffices for the single factor \(Qe^\sigma\) after enlarging \(Q\).

When at least \(D'n'/100\) arrows are weak, the surviving outgoing count of weak arrows is at least \((0.01-4\lambda')D'n'\) after any allowed omission.
This exceeds \(0.00401D'n'\), forcing enough targets for the common extension each time.
After the initial offset and extension, each operation takes an error \(h\) to at most \(Q^2 e^{-\sigma}h+2Q^2\xi\).
Here \(H_1\le 1+200H_0 b^{18}\le b^{20}\) and \(H_1\log Q=o(\sigma)\).
Thus \((4Q^2)^j(e^{-j\sigma}+\xi)\) stays below \(Q^{-1}\) at every step \(1\le j\le H_1\), and \(H_1\sigma\ge2t\) gives final log error at most \(-t+o(g)\).

In the other case the strong core retains at least \(0.08D'n'\) undirected edges after pruning.
Small-set sparsity forces doubling up to \((\log n')^4\), which \(2^{H_0}\) exceeds.
Sampling roots with probability \(1/(2(\log n')^2)\) misses some such ball with probability \(o(1)\) and exceeds the root budget with probability at most \(1/2\).
Propagation from the roots costs at most \(g/100+O(H_0 b)\) in the logarithm.
Since \(g/t\le b^{-13}\), the strong input condition holds even at the last step.
In either branch the common extension and the final incoming intersection have ample polynomial slack for the stated error \(e^{-t+g/5}\).
From at least \(n'-6\lambda n\) computed sources the mean available incoming count on any \(\lambda n\) or more retained targets is at least \(D(0.35(u-1/n-6\lambda)-3\rho/\lambda)>10^{-5}D'\).
Extending also to missed sources therefore leaves at most \((\varepsilon+4\lambda)n\) omissions in \(V_0\).

### Counting and validation

The common first-graph lists cost at most \((2n+1)^{4KDn}\) choices across all samples.
Subgraphs, sites, root bits, weak bits, transverse pairs and the last extensions cost \(O_D(n)\) bits per sample.
The bits and fixed orders determine successive target sets even when omissions change.
Each rational operation has bounded arity and multiplies maximal degree by at most a constant.
There are only polynomially many intermediate denominators and candidate comparisons since \(H_1\le b^{20}\) and \(K\) is fixed.

Writing \(M\) for two plus twice the sum of the real test degrees after clearing denominators, the short branch has \(\log M=O(b)\) in \(O(n/b^2+n^\delta)\) variables.
The long branch has \(\log M=O(b^{20})\) in \(O(1+n^\delta)\) variables, since its initial offsets require only pool values.
Both products of dimension and \(\log M\) are \(O(n)\), including a free threshold.
Thus the strict sign bound gives \(\exp(O(n\log n))\) records over all samples and discrete choices.
The actual wedge errors are at most \(n^{O(1)}e^{-t+g/5}\) uniformly over the candidates.
Together with \(e^{-t}\) these are negligible compared with the lower trial threshold, and the upper trial threshold is negligible compared with \(e^{-t+g}\).
Avoiding finitely many ties leaves strict open tests, including nonzero denominators, so rational representatives give the same Borel enumeration.

Conditional only on the first graph, validation failure on a cut with fewer than \(n^{2-\chi}\) listed edges would require at least \(\eta^2 b_n n/16\) unordered second-graph edges on the list against mean at most \(2b_n n^{1-\chi}\).
The tail exponent of order \(b_n n\log n\) pays for all records and cuts before conditioning on the event.
The sampling failure bound \(n^2(2n+1)^K e^{-s\zeta^2/2}\) tends to zero for large fixed \(L\) in \(s=\lceil L\log n\rceil\).
Losses and missed endpoints cost at most \(2\rho+60\lambda/\zeta<\eta^2/8\) in units of \(b_n n\).
Each remaining second-graph move uses the same list across samples.
Validation and then sampling therefore give the required population bound per qualifying edge.
The failing-subset argument preserves the labels, moves and implication, and finite Borel restrictions still allow integration and finite choices.

### Analytic estimate and compression

On rescaling, the Taylor coefficients are bounded by \(e^A R^{-k}\) by taking Fourier coefficients on the circle of radius \(R=n^\gamma/2\).
The tail is bounded by \(e^A R^{-j-1}/(1-R^{-1})\le e^B\) eventually since \(\log R\ge\gamma\log n/2\).
For a root \(|\lambda|\le2\), the negative part of the log distance has normalized disk integral at most \(2\int_0^1 r|\log r|\,dr=1/2\).
For \(|\lambda|>2\), the ratio of maximal to minimal distance is at most three.
Hence the mean deficit for the polynomial is \(O(j)\), bounding its log supremum by \(B+\log 2+O(j/\omega)\).
Adding back the tail proves (3), also for a vanishing polynomial.

At a good \(z_0\) the norm exceptions and the exceptions for any one direction inside \(S\) each number at most \(\varepsilon n<0.01|S|\).
The translated projection grid of F0431 gives two separated sets of size at least \(|S|/5>\eta n\).
Only cuts from each of these sets are needed.
Fewer than \(2\eta n\) targets fail one of the two incoming counts, and averaging over anchor pairs covers at least \(\eta n^{1-2\chi}\) remaining sites per step while at least \(\eta n\) remain.
Thus \(|E|\le(3\eta+\varepsilon)n\) and \(\dim V\le 2\eta^{-1}n^{\delta+2\chi}\le n^{1/10}\) eventually.

Each fixed numerator has the improved bound on at least \(0.9(1-\zeta)>0.8\) of \(D\), since changing basis costs at most \(2l\) in log modulus.
Its global upper exponent is \(2l+O(b)\), so (3) gives (4).
For a pair determinant the lower exponent at \(z_0\) is \(-2l-O(1)\).
If the bad set had fraction at least \(1/4\), (3) would bound the log supremum by
\[
 -C(l+1)+C_{\gamma,1/4}\bigl(1+(2l+C(l+1))/b\bigr).
\]
Choosing \(C\) first and then \(n\) large contradicts the lower bound uniformly for \(l\ge0\).

Contraction with a fixed unit vector in the orthogonal complement cancels the two coefficient families exactly, costing at most \(\sqrt n\) on the numerator bounds.
The identity \(d_{ik}w=(P_i\wedge w)P_k-(P_k\wedge w)P_i\) costs only \(O(l+1)\) more in log modulus on the good fraction for that pair.
For each component the last application of (3) has gap at most \(t+l\) whenever the improved upper exponent is below \(l\).
Otherwise the original bound suffices.
This works separately for each group, including at determinant zeros by transfer to all of \(D\).
The estimates are uniform in the contracting vector, and duality and summation cost \(O(b)=o(g)\) in the exponent.

### Sources and limits

I checked the changed estimates and interfaces directly and used the earlier reviews below for unchanged arguments.
The local strict sign proof suffices, with Milnor attribution checked in F0413 v2.
The new analytic estimate uses elementary coefficient and integral bounds.
I found no unresolved source input.
The ledger and Task identify the intended application.
This review does not supply the data for that application, sum losses across singular scales or establish completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Graph precision](../../claims/Yin_C_F0449_v1.md#statement) | Threshold range, order of choices, constants, exceptional mass, losses and all cuts. |
| [Finding](#finding) | [Two columns](../../claims/Yin_C_F0449_v1.md#analytic) | Additional hypotheses, one test, fixed exceptional set and subspace, uniform bound (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0449_v1.md#proof) | Complete proof beginning with the two lengths, precision requirements, errors and extension. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_F0449_v1.md#count) | Branch dimensions, degrees, strict signs, measurable records and validation. |
| [Finding](#finding) | [Taylor estimate](../../claims/Yin_C_F0449_v1.md#transfer) | Tail, polynomial deficit and uniformity in (3). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0449_v1.md#compression) | All steps from row selection through division and duality. |
| [Finding](#finding) | [Labeled stars](../../claims/Yin_C_F0438_v1.md#statement) | Certificate quantifiers and all hypotheses carried into (1). |
| [Finding](#finding) | [Moves](../../claims/Yin_C_F0438_v1.md#moves) | Label retention, split, test budget and failing subset. |
| [Finding](#finding) | [Interior graph](../../claims/Yin_C_F0438_v1.md#graph) | Cut, degree, cap, pair and omission bounds and incoming extension. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0438_v1.md#count) | Samples, common lists, losses and finite Borel version. |
| [Finding](#finding) | [Graph conventions](../../claims/Yin_C_F0430_v1.md#statement) | Marks, allowed edges, oriented weights and candidates. |
| [Finding](#finding) | [Split](../../claims/Yin_C_F0430_v1.md#graphs) | Conditional and marginal mark laws. |
| [Finding](#finding) | [Unused marks](../../claims/Yin_C_F0430_v1.md#validation) | Conditional binomial tail and population sampling. |
| [Finding](#finding) | [Finite restrictions](../../claims/Yin_C_F0435_v1.md#rates) | Failing-subset and measurable selection observations only. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0429_v1.md#statement) | Deterministic graph and vector hypotheses with modified precision. |
| [Finding](#finding) | [Line formulas](../../claims/Yin_C_F0429_v1.md#formulas) | Residuals, determinant margins and common extension. |
| [Finding](#finding) | [Many weak arrows](../../claims/Yin_C_F0429_v1.md#many) | Changing source sets, initialization and contraction recurrence. |
| [Finding](#finding) | [Few weak arrows](../../claims/Yin_C_F0429_v1.md#few) | Core, ball growth, roots and propagation. |
| [Finding](#finding) | [Formula count](../../claims/Yin_C_F0429_v1.md#count) | Repeated decisions, degrees, denominators and Borel listing. |
| [Finding](#finding) | [Strict signs](../../claims/Yin_C_F0409_v2.md#signs) | Direct bound (2) and application in each branch. |
| [Finding](#finding) | [Separated rows](../../claims/Yin_C_F0431_v1.md#panels) | Projection grid on the restricted source set. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_F0431_v1.md#proof) | Two incoming counts, greedy groups and exceptions. |
| [Finding](#finding) | [Group spans](../../claims/Yin_C_F0431_v1.md#division) | Coefficient cancellation, determinant identity and duality. |
| [Finding](#finding) | [Proposed precision](../../ledger/Yin_L_F0080_v9.md#precision) | Origin and scope of the graph and analytic estimates only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Task context only. |
| [Finding](#finding) | [Labeled graph review](Yin_R_F0442_v1.md#finding) | Unchanged label, graph, incidence and test selection arguments. |
| [Finding](#finding) | [Mark review](Yin_R_F0434_v1.md#finding) | Pool, splitting and sampling facts. |
| [Finding](#finding) | [Recovery review](Yin_R_F0433_v1.md#finding) | Unchanged graph arguments and rational operations. |
| [Finding](#finding) | [Sign review](Yin_R_F0413_v2.md#finding) | Existing attribution check for Milnor. |
| [Finding](#finding) | [Column review](Yin_R_F0435_v1.md#finding) | Projection grid, covering and coefficient spans. |
