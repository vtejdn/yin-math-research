---
author: Yin
---

# Independent review of the preparation for a small transpose defect

## Finding

On 2026-12-26T04:08 UTC an isolated agent who had no part in developing the proof independently reviewed the full [statement and proof](../../claims/Yin_C_F0545_v1.md#statement) of Yin_C_F0545_v1 for Yin.
The initial inputs were the fixed candidate, its listed dependencies, the Task scope, the necessary linked definitions and the applicable rules.
No development discussion, author defense or prior review finding was supplied or used.

**Verdict.** The argument establishes the claim for each prescribed deterministic \(r_n=o(n)\), with the original exposure order and the residual test specified below.
I found no gap requiring repair.
I checked the cited results at the interfaces used here, including the probability estimates needed to strengthen the enlarged exterior tests.
This finding does not re-audit their full chains or decide the array convergence question in F0012 v4.

### The random scale and the range

The lower quantile \(u\) satisfies both probability inequalities even at an atom, including zero.
Each off-diagonal coefficient block depends only on its unordered edge.
If the minimum in (4) were at least \(\eta n\), each prescribed cover of at most \(2\delta n\) sites would leave total disagreement probability at least \(\eta n/2\) for small \(\delta\).
Independence gives the exponential bound before the union over covers.
The endpoints of a maximal matching cover the graph.
The matching therefore has more than \(\delta n\) edges except with exponentially small probability.

The matching is chosen from the paired samples before the fair bits are drawn.
Conditional on those samples, the diagonals and all other bits, any two successful assignments give, for each coefficient, a difference of rank at most \(2r_n\) up to operator error \(2u\).
On a changed edge the corresponding difference block for some coefficient has norm strictly above \(2u\).
Different matching edges give orthogonal row and column supports, so the counts above \(2u\) add within each coefficient.
Thus every successful assignment lies within \(2ar_n\) bit changes of any one success.
The ball has \(\exp(o(n))\) elements among at least \(2^{\delta n}\) possibilities, contradicting the unconditional lower bound \(n^{-4}\).
This also covers \(r_n=0\).

Averaging over the second copy gives the deterministic centers.
If \(N\) counts failed edges off \(I\), then \(\mathbb E e^N\le \exp((e-1)\sum p_{il})=\exp(o(n))\) with the sum off \(I\).
Since \(|P|\le2N\), the stated deterministic size rates follow.
The exceptional blocks have range in the \(q|P|\) coordinates above \(P\).
The remaining error has both block row and column sums bounded by \(2nu\).
Compression preserves the rank approximation, so truncating each \(D_\nu\) at \(r_n+qp_n\) costs at most \(\epsilon+2nu\).
After compression to \(O\), the projection in (2) kills both the exceptional range and the truncated range, leaving at most \(\epsilon+4nu\) per coefficient.
The dimension cost before restriction for \(\mathcal L\) is at most \(2aq(r_n+qp_n)\).
Under the two range conditions the same projection annihilates both the correction and its transpose.
The coefficients \(b_\nu\) are bounded on each compact regular patch.
Their evaluation rows span \(\mathbb C^a\), since a relation at every regular evaluation would be a field identity.
Inverting \(a\) independent rows expresses each numerical coefficient matrix as a sum of \(a\) matrices of rank at most \(h_n\), proving the zero-scale assertion.
The probability bounds are unconditional even when low field rank occurs only on selected samples.

### Marks and exposure

Use the candidate representation on color \(d\) alone.
With the other colors fixed, two passing candidates differ by at most \(4u\) in each numerical block.
Evaluation gives (3) with \(Cu\), where \(u\le\epsilon\) except on the stated event of probability at most \(n^{-4}\).
If a pair is eligible but lost off \(I\), the conditional probability of an actual failure is at least \(b_n/n\).
Thus the expected loss off \(I\) is \(o(n^2)\), and \(I\) itself meets only \(o(n^2)\) pairs.
This loss is negligible uniformly in cuts with both sets of fixed positive fractional size.
Retention uses independent pair data before the marks.
The eligibility margin leaves room for the lower bound \(0.4\), then for the marked bound \(0.3b_n/n\) relative to cut size.
Weights of at most two and \(b_n\to\infty\) allow the stated unions, and deletion only decreases the upper counts.
No phase estimate is transferred.

The ordinary filtration first reveals the diagonals and edges touching \(A\).
This determines \(\mathcal L\), \(P\cap A\) and the first admissible \(T\), since the first test uses output only on \(A\).
Revealing edges meeting \(T\) then leaves the interior product law.
This assertion does not condition on the full \(P\), the enlarged space, the candidate graph or success of the estimates.
The separate mark assertion concerns the marks given the candidate data.

### Exterior estimates and observations

At fixed fractions the copied-row count has exponential room for the additional \(2\dim\mathcal L=o(n)\) real parameters.
The two tests use only the identity multiplier.
Each site counted among the large inputs of a violating witness lies outside the eliminated set used for that witness.
The conjugate columns are supported at the input on that eliminated set, so they cannot cancel the variance from that witness's independent Gaussian coefficient at the selected site.
Coordinate translations can affect only \(|P|\) rows, and uniform leakage controls the restored exterior inputs.
These arguments give exponentially small failure at fixed fractions, allowing the start of step \(j\) to be delayed until failure is at most \(n^{-j}\) and \(1+c_\sigma^{-1}\le\log n\).
The second range keeps a fixed upper fraction and constant.
Dropping the translations recovers the ordinary tests with the original correction ranges, including the hypotheses used for the tail, force and recovery conclusions.

For the polynomial estimate, project the residual off the sources onto the complement of the restricted enlarged range.
Any required correction columns lift and extend by multiplication by the adjoint of the isometry.
The first exterior test avoids the sources and the second can erase them.
The recurrence costs at most \(\exp(C(\log n)^2)\), so whitening still leaves a negligible residual.
Adding \(P\) to the initial erasure costs \(o(n)\) sites.
At index \(\lfloor\theta' n\rfloor\) for sufficiently small fixed \(\theta'>0\), the exterior bound supplies a site of squared norm \(O(1/n)\) among the additional erased sites.
Gram determinant minimality gives that same cap on the retained sites, making the diagonal error \(o(1)\).

For each fixed erasure, \(T\) inside it and a disjoint cross group, the old rows of the added columns are known from the old submatrix and the independent specifications.
The coordinate outputs on \(P\) have disappeared.
With \(p=qh\), projecting out the remaining columns costs at most \(p(2g|T|+\dim\mathcal L)=o(n)\) dimensions in the covariance test.
This leaves the positive linear margin for arbitrary drift.
In the polynomial test these same columns can instead be given free complex coefficients, disjoint from the constrained blocks.
The dimension deficit remains at least \(\eta n/5\), which suffices for the Gaussian tube bound even for singular real row covariances.
The extra choices of \(T\) cost \(\exp(o(n))\).
Neither comparison conditions on the successful choice of any erasure, and the common input bounds are charged once.
The resulting summability works under arbitrary cross-size coupling.
The Borel range projections and compact tests give the exceptional-area conclusion by integration over the finitely many sheets.

Conjugation preserves the enlarged space, so the argument also applies in the transposed orientation.
For a frame combining both kinds of solutions, the required residual bound \(e^{-(\log n)^4}\) applies to the whole isometry in one common orientation modulo that space off the sources.
Indeed \(M_{O,O}z=-M_{O,O}^{\mathsf T}z+(M_{O,O}+M_{O,O}^{\mathsf T})z\).
For transposed columns of the isometry this conversion can cost \(Cn\epsilon\) by (2).
Separate small residuals alone need not supply the required estimate through this bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0545_v1.md#statement) | All assertions, including field rank, corrections, marks and the combined-frame hypothesis. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0545_v1.md#argument) | Full proof, beginning with the lower quantile, matching and conditional counting. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0545_v1.md#centers) | Endpoint count, singular truncation, range bound and thinning. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0545_v1.md#sites) | Both exterior ranges, schedule, ordinary tests and exposure. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0545_v1.md#visibility) | Enlarged translations, cap, covariance, polynomial image and area. |
| [Finding](#finding) | [Array question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and arbitrary coupling only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and truncated diagonal conditions. |
| [Finding](#finding) | [Algebraic coefficients](../../claims/Yin_C_F0493_v1.md#statement) | Fixed extension and regular evaluations. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict tuple, active noise and dual orientations. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0502_v1.md#statement) | Original ranges, sources, quantifiers and revelation order. |
| [Finding](#finding) | [Polynomial estimate](../../claims/Yin_C_F0539_v1.md#statement) | Fixed width, degree, thresholds, transpose and area. |
| [Finding](#finding) | [Candidate representation](../../claims/Yin_C_F0441_v1.md#statement) | Single active color, mark law and ordered counts. |
| [Finding](#finding) | [Eligibility](../../claims/Yin_C_F0441_v1.md#sampling) | Pair independence, probability margin and fixed cut fractions. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0419_v1.md#direction) | Simultaneous tests and exponential margin at fixed fractions. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0419_v1.md#exterior) | Both ranges with conjugate columns, translations and endpoints. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0419_v1.md#frames) | Old columns, rank cost and erasure choices. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0419_v1.md#compatibility) | Conditional law after ordinary preparation. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform trimmed estimate and common input events. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-accuracy row coupling and union costs. |
| [Finding](#finding) | [Schedule](../../claims/Yin_C_F0502_v1.md#ordinary) | Slow choices of fractions and bounds. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Stretch after erasure and source treatment. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#tail) | Original correction and reverse exposure requirements. |
| [Finding](#finding) | [Force and recovery](../../claims/Yin_C_F0523_v1.md#proof) | Use of the original range only. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0539_v1.md#whitening) | Gram minimization, cap, diagonal error and covariance. |
| [Finding](#finding) | [Arbitrary drift](../../claims/Yin_C_F0417_v2.md#flat) | Positive projected noise margin at fixed width. |
| [Finding](#finding) | [Tube estimate](../../claims/Yin_C_F0539_v1.md#volume) | Deficit, free variables and affine map uniformity. |
| [Finding](#finding) | [Gaussian rows](../../claims/Yin_C_F0539_v1.md#gaussian) | Covariance requirements after rescaling. |
| [Finding](#finding) | [Polynomial comparison](../../claims/Yin_C_F0539_v1.md#cross) | Old image, disjoint constraints, fresh rows, nets and summability. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0539_v1.md#area) | Borel projection, compact tests and integration. |
