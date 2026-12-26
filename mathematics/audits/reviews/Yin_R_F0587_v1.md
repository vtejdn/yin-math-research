---
author: Yin
---

# Independent review of the site comparison for nearly signed tuples

## Finding

At 2026-12-26T10:13 UTC an isolated Codex reviewer for Yin checked the whole [statement](../../claims/Yin_C_F0584_v1.md#statement) and [argument](../../claims/Yin_C_F0584_v1.md#argument) of Yin_C_F0584_v1 as specified in the [candidate decision](../../claims/Yin_C_F0584_v1.md#decision-phases-candidate) of 2026-12-26T10:05 UTC.
The reviewer had no part in developing the proof and received the fixed candidate, its prescribed inputs and the review instructions without development discussion, author defenses or prior findings.
The review checked the linked mathematical inputs at their uses below.
It did not re-audit the full upstream proofs or the original proof of real quantifier elimination.

**The argument establishes (3) under (1) and (2)**, including the deterministic choice from one color, both transpose signs, arbitrary nonzero noise ranks, sample-dependent witnesses and the zero threshold.
I found no unresolved proof gap at this scope.
The result concerns a fixed evaluation.
It supplies neither uniform control over a spectral domain nor a completion finding for the planar problem.

### Probability and scale

At each size, failure of the implication for a fixed input tolerance depends only on the data at that size.
For fixed data the set of thresholds satisfying the conclusion is closed, since bounds on both matrices and both inverses give a compact parameter set and the singular count tests are closed inequalities on ordered singular values.
Thus a violating positive threshold can be increased to a rational one still giving failure, or one can use the permitted upper endpoint.
The premise persists under this increase.
At each such threshold the admissible site witnesses form a compact set, and real quantifier elimination with parameters makes lexicographic selection measurable.
This also permits tests over the finite-dimensional families in the proof.

If no deterministic \(\gamma\) works, then for each admissible \(\gamma\) infinitely many violations occur with positive probability.
Intersecting the violations at each size with any fixed finite list of almost-sure eventual tests preserves this positive probability of infinitely many occurrences.
Summability would contradict this, so the selection with probability at least \(n^{-4}\) works with expanding finite lists and vanishing input tolerances.
No independence between sizes is needed.
Bounded concentration applied to the truncated diagonal squares controls both the number cut and the remaining normalized squared norm.
The off-diagonal second moments give probability \(O(n^{-3})\) for norm above \(n^2\).
In particular cutting before the calculations and restoring after the last coefficient replacement charges only \(o(n)\) rank for arbitrarily large diagonal entries.

### Uniform rectangular estimate

The small subspace of the transpose has dimension at least \(mk-(g+1/2)k=k/2\), counting kernel directions.
Successive Hermitian compressions leave a positive fraction of \(k\) because \(m=g+1\) is fixed.
The scalar Gram matrix has trace one, so one rotated component has weight at least \(1/\sqrt m\).
The rotation of the maps by \(U\) requires the conjugated entries of \(U\) on the weights as in (6).
No division by the smaller weights occurs.

For any resulting isometries, the expected lost trace under the row cap is \(O(nk/(L^2d_1^2))\).
Since \(d_1\) is at least a fixed multiple of \(k\), one can fix \(L\) after \(\kappa\) and retain the required lower Gram bound together with bounded probe norms.
For a fixed net center the capped covariance in each color is the conjugate of the capped Gram matrix.
The colors give separate blocks, hence a positive lower bound on the full complex covariance.
The row cap bounds each scaled summand by \(L\) times the entry modulus.
The averaged Lindeberg assumption therefore gives the stated fixed-accuracy comparison outside \(o(n)\) deterministic columns, uniformly over centers.
Each uncapped contribution is independent of its capped part.

Even with singular real covariance, a bounded complex right inverse of \(F\) gives a bounded complex input mapping to the identity matrix after reshaping.
Hence the top homogeneous determinant polynomial has a uniform positive lower bound in coefficient norm.
Its supremum on the real unit sphere controls that norm by homogeneity and polynomial uniqueness.
Conditioning perpendicular to a maximizing real direction leaves a polynomial of degree \(p\) with leading coefficient bounded away from zero for every shift.
The root bound then costs \(O(t^{1/p})\) in probability.
The bounded norm test is essential in passing from small minimum stretch to a determinant bound at the coupled center.
Uniform leakage applies also to transposed rectangles by conjugating the test vectors.
After the two exceptional allowances and the deterministic bad columns, at least \(\lfloor\epsilon n/3\rfloor\) columns would still satisfy the relaxed tests at one center.
Independence gives a factor \((C t^{1/p})^{\lfloor\epsilon n/3\rfloor}\), which gives exponential decay even after summing over the net and the column sets since \(2\kappa sp<\epsilon/(4p)\) and \(t\) is chosen last.
The union bound precedes selection of the probes from the data.

In particular the factor \(\sqrt n\) in \(C_v\) causes no loss in (5).
Writing \(T\) for the entire restricted transpose gives
\[
 \sum_v\|C_vw_v\|^2
    =n\sum_{\ell=1}^p\|T y_\ell\|^2
    \le n u^2\sum_{\ell=1}^p\|y_\ell\|^2 .
\]
The count bound from this sum and the minimum stretch test each use half the exceptional fraction.
This yields one unit combination with error \(O_\epsilon(u)\) simultaneously for every color.

### Switching and validation

The direction cutoff and excluded edges in the one-color construction can be chosen for each color from its own off-diagonal laws.
The switch test uses one color at a time, so it requires no common cutoff depending on the other laws.
The independent difference has second moment \(2/n\), with at most \(1/n^2\) lost below the lower cutoff and \(o(1/n)\) above the upper cutoff on good edges.
The weighted mean squared distance of the signed direction from one tends to zero off \(o(n^2)\) edges by (1).
For \(v_{lj}\ne0\) put \(r=|u_{ij}-a_{il,j}v_{lj}|/(10|v_{lj}|)\).
If more than three quarters of the tilted mass lay within radius \(r\) of \(u_{ij}/v_{lj}\), the two medians and projection would place \(a_{il,j}\) within \((1+2\sqrt2)r\) of that center, contradicting a positive tested distance.
For \(v_{lj}=0\) the discrepancy is independent of direction.
Removing the weight gives the required probability of a change larger than \(5n^3s\).

For a small maximal matching its endpoints leave at least \(\epsilon n^2/2\) uncovered violating good pairs.
The independent second experiment sees at least \(c_\epsilon n/\gamma_n^2\) large uncovered changes with probability at least one half for the first experiment's chosen witness.
After conditioning up to swaps, the two sets of strict exceedances have only polynomially many joint patterns in the fixed real dimension.
Increasing \(s\) slightly preserves strict exceedances and resolves boundary equalities.
Each uncovered large change prescribes a swap or makes the event impossible, so the exponent dominates the cost of all covers.

For a prescribed matching, maximization over all pivot orders gives inverse norm at most \(k/((n+1)s)<1/s\) for a nonempty pivot, forcing \(k\le\beta n\).
Bordering controls each untouched diagonal residual even for the empty pivot.
The separation exceeds twice the residual bound, so a feasible bit must give the strictly nearer value.
After the incident bits are fixed the cleared comparisons have degree at most \(2(k+1)\), and a comparison vanishing identically admits no strictly nearer choice.
The strict sign bound thus applies again.
The logarithmic count per \(n\) for pivot choices and incident bits tends to zero as \(\beta\) decreases, below the matching cost for fixed \(\epsilon\).
This argument is uniform in the size of the fitted coefficients.

For the \(2g+1\) repetitions, conditioning retains every entry outside the rectangle and its reflection.
If the single-member event has probability \(b\), Jensen gives joint probability at least \(b^{2g+1}\).
The training rectangles use disjoint unordered edges and their usual laws before imposing joint success.
After division by each member's own \(\theta_a\), each stack has at most \(gk\) common row dimensions plus \(o(n)\) exceptional rank at norm error \(e^{o(n)}\).
Transposition on the other training rectangle exchanges the roles of the two weights.
Eliminating a largest coefficient each time costs bounded factors and at most \(g+1\) exceptional allowances on each side.
The two surviving lists together omit at least one member.
For each possible omission, the other members determine a span of row weights and a span of column weights independently of the omitted member's validation rectangle before imposing success.
Testing all such spans permits the eventual omission and the coefficients, including the unrestricted ratios \(\theta_a/\theta_b\), to depend on the data.
Only the omitted member's threshold multiplies its approximation errors.

Choosing the fitting exceptions below both the rank and pair allowances before fixing \(\kappa\) leaves room for (7).
The norm bounds on the cut inputs and the factor \(100n^4\) cost \(e^{o(n)}\).
The exponential exceptional probabilities cannot cover a polynomial joint lower bound.
The fixed finite partition and finitely many channel entries allow this comparison for any fixed positive pair fraction and logarithmic loss.
Taking these tolerances down slowly leaves positive probability of (8) together with the original selected failures.

### Channels and deterministic phases

The retained maximum used for normalization has subexponential reciprocal by the \(\eta n\) lower count.
Common neighbors and the two joint noise margins imply that the diameter of each normalized list tends to zero.
Tightness suffices for replacing them by constants in singular measure, by splitting each input at a fixed large singular value.
For the signed error (1) bounds the expected count beyond any fixed tolerance by \(o(n)\), and changing one independent upper row with its reflection costs bounded rank.
Concentration and the diagonal cut then give the claimed convergence in singular measure.
The repeated drift block forces the drift equation in every limit.
By the intertwining lemma for the whole tuple, every subsequential limit of the two reference blocks consists of the same scalar matrix twice.
The normalized maximum is one, so the scalar in each limit has modulus one and the retained inverses are uniformly bounded.

For a common neighbor the reverse equations give \(K_jP_i=p_{ij}K_jP_r+O(E_0)\), with the same phase as in \(D_iK_j\) by conjugacy.
Transposition and the vertical margin give the first ordering \(P_i=D_i^{\mathsf T}P_r+O(E_0)\).
For \(z=a_{il,j}p_{lj}/p_{ij}\), comparing both orientations bounds \((z-z^{-1})K_jP_r\) by \(O(E_0)\).
Activity and bounded inversion give a fixed positive norm margin, and \(z\to1\) excludes the other root.
Thus (10) holds at the original relative precision.
It also gives \(K_jP_r D_i^{\mathsf T}=p_{ij}K_jP_r+O(E_0)\), justifying the second ordering used for the drift.

In the channel congruence the drift becomes \(B'\Lambda_i-\Lambda_i K'_0\) up to the allowed error.
At a noise-free entry the rank test therefore discards only \(o(n)\) diagonal positions.
Dividing phases by their values at the new reference cancels \(B'\) on drift-only edges, and on noise edges both endpoint phases already agree with the corresponding color phase.
Strict expansion survives the invertible changes of bases and rules out a disconnected graph.
Every active color has a nonzero entry, so the resulting common phase also gives (11) for colors outside the chosen basis.
This includes the single-vertex graph.

The quantile comparison with constant phases puts \(Z_i\) near one common unit number off \(o(n)\) sites.
After removing a common unit factor, the signed difference at \(i,l\) becomes \((W_j)_{il}-\sigma_j\overline{Z_i}Z_l(W_j)_{li}\).
The off-diagonal variance \(1/n\) therefore preserves the \(o(n)\) mean bound for all colors.
At relative precision, intersection of the minimizing pairs with (11) gives a row determining the common ratio on at least \(0.97n\) sites.
Every retained row then has a strict majority giving \(Z_i=\mu\lambda_i+O(E_0)\).
Multiplication on both sides by \(D_n^{-1}\) turns the two orientations into \(D_n^{-1}VD_n\) and \(D_nMD_n^{-1}\) in site notation.
The choices \(G=Q_*^{-1}\) and \(R=P_*^{-1}\) give \(G\widehat V\simeq\widehat M R\) and \(K_jR-GK_j=O(E_0)\).
In \(G^{-1}\widehat M R-\widehat V\), replacing \(G^{-1}K_jR\) by \(K_j\) on the cut inputs leaves exactly the drift and signed difference in (3) up to rank \(o(n)\) and norm \(\theta e^{o(n)}\).
These bounds contradict failure at fixed \(\delta\).
At a fixed eventual size any witness at zero meets the premise at every positive admissible threshold, so compactness and continuity of ordered singular values prove the endpoint.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0584_v1.md#statement) | Entire fixed-evaluation implication, choice of gauge, quantifiers and endpoint. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0584_v1.md#argument) | Whole proof from the selection of failures through the final contradiction. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0584_v1.md#rectangle) | Compression, covariance, determinant, net and probe normalization. |
| [Finding](#finding) | [Switches](../../claims/Yin_C_F0584_v1.md#switch) | Uniform matching, sign counts and pivot prediction at all positive scales. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0584_v1.md#validation) | Conditional repetitions, two fits, joint omission and pair errors. |
| [Finding](#finding) | [Channels](../../claims/Yin_C_F0584_v1.md#channel) | Inversion, relative phase equations, drift and connectedness. |
| [Finding](#finding) | [Site phases](../../claims/Yin_C_F0584_v1.md#phase) | One-color gauge, signed distance and final channel pair. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the array application only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Variance, independence, truncation and coupling hypotheses. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion and joint noise margins. |
| [Finding](#finding) | [Quantifier elimination](../literature/Cos00/readme.md#ordered-real-field) | Applicability of the recorded theorem to finite tests and selection. |
| [Finding](#finding) | [Numerical conventions](../../claims/Yin_C_F0558_v1.md#argument) | Rank and norm bookkeeping and the probability comparison. |
| [Finding](#finding) | [Weak singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Tightness for the individual inputs. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform bounds for vectors in the rectangular test. |
| [Finding](#finding) | [Quadratic test](../../claims/Yin_C_F0553_v1.md#quadratic) | Comparison with the fixed-dimensional determinant argument. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-accuracy coupling on capped rows. |
| [Finding](#finding) | [Gauge construction](../../claims/Yin_C_F0554_v1.md#argument) | Law-dependent phases, quantile and medians. |
| [Finding](#finding) | [Direction law](../../claims/Yin_C_F0414_v1.md#directions) | Cutoffs, direction weights and concentration near one. |
| [Finding](#finding) | [Median discrepancy](../../claims/Yin_C_F0554_v1.md#validation) | Lower probability for a switched entry. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Fixed real dimension with degrees up to order \(n\). |
| [Finding](#finding) | [Count concentration](../../claims/Yin_C_F0559_v1.md#shifts) | Rank changes under a single row exposure. |
| [Finding](#finding) | [Intertwiners](../../claims/Yin_C_F0424_v1.md#pairs) | Scalarity for the limiting pair including drift. |
| [Finding](#finding) | [Connectivity](../../claims/Yin_C_F0421_v3.md#connectivity) | Basis congruence and drift-only comparison without an anchored color. |
| [Finding](#finding) | [Signed normalization](../../claims/Yin_C_F0560_v1.md#argument) | Second moments under the diagonal conjugation. |
| [Finding](#finding) | [Median comparison](../../claims/Yin_C_F0554_v1.md#gauge) | Common ratio and recovery of all retained phases. |
